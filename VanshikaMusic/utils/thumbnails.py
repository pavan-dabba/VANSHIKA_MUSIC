
# -----------------------------------------------
# VanshikaMusic - Custom Birthday Thumbnail
# -----------------------------------------------

import os
import hashlib
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../..")
)

TEMPLATE = os.path.join(BASE_DIR, "birthday_thumbnail.png")

def _font(size):
    fonts = [
        os.path.join(BASE_DIR, "poppins-bold.ttf"),
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ]

    for path in fonts:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)

    return ImageFont.load_default()


async def get_thumb(videoid: str, title: str = ""):
    if not os.path.isfile(TEMPLATE):
        return getattr(
            __import__("config"),
            "YOUTUBE_IMG_URL",
            None
        )

    os.makedirs("cache", exist_ok=True)

    title = str(title or videoid or "Now Playing").strip()
    title = " ".join(title.split())

    image = Image.open(TEMPLATE).convert("RGB")
    draw = ImageDraw.Draw(image)

    width, height = image.size

    # Center of the existing bottom black box
    center_x = int(width * 0.76)
    center_y = int(height * 0.945)

    max_width = int(width * 0.34)

    font_size = int(height * 0.045)
    font_size = max(18, font_size)

    while font_size > 14:
        font = _font(font_size)
        bbox = draw.textbbox((0, 0), title, font=font)
        text_width = bbox[2] - bbox[0]

        if text_width <= max_width:
            break

        font_size -= 1

    # Draw song title without changing the template
    draw.text(
        (center_x, center_y),
        title,
        font=font,
        fill="white",
        anchor="mm",
        stroke_width=1,
        stroke_fill="#ff4fa3"
    )

    key = hashlib.md5(
        f"{videoid}_{title}".encode()
    ).hexdigest()[:12]

    output = os.path.join(
        "cache",
        f"birthday_{key}.jpg"
    )

    image.save(output, "JPEG", quality=95)

    return output


async def gen_thumb(videoid: str, title: str = ""):
    return await get_thumb(videoid, title)
    
