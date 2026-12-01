
import os
import hashlib
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../..")
)

TEMPLATE = os.path.join(BASE_DIR, "birthday_thumbnail.png")
CACHE_DIR = os.path.join(BASE_DIR, "cache")

FONT_PATH = os.path.join(
    BASE_DIR, "VanshikaMusic", "assets", "font.ttf"
)


async def get_thumb(videoid: str, title: str = ""):
    if not os.path.isfile(TEMPLATE):
        raise FileNotFoundError(
            f"Birthday thumbnail not found: {TEMPLATE}"
        )

    os.makedirs(CACHE_DIR, exist_ok=True)

    title = " ".join(str(title or "Now Playing").split())

    image = Image.open(TEMPLATE).convert("RGB")
    draw = ImageDraw.Draw(image)

    width, height = image.size

    # Song name position inside bottom black box
    center_x = int(width * 0.76)
    center_y = int(height * 0.945)
    max_width = int(width * 0.32)

    font_size = 38

    while font_size >= 14:
        if os.path.isfile(FONT_PATH):
            font = ImageFont.truetype(FONT_PATH, font_size)
        else:
            font = ImageFont.load_default()

        bbox = draw.textbbox((0, 0), title, font=font)
        text_width = bbox[2] - bbox[0]

        if text_width <= max_width:
            break

        font_size -= 1

    # Shorten only if the title cannot fit
    if text_width > max_width:
        while title and text_width > max_width:
            title = title[:-2].rstrip() + "…"
            bbox = draw.textbbox((0, 0), title, font=font)
            text_width = bbox[2] - bbox[0]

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
    ).hexdigest()

    output = os.path.join(
        CACHE_DIR, f"birthday_{key}.jpg"
    )

    image.save(output, "JPEG", quality=95)

    return output


async def gen_thumb(videoid: str, title: str = ""):
    return await get_thumb(videoid, title)
    
