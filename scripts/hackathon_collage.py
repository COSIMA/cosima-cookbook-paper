"""Build the hackathon dress-up photo collage (hackathon-collage.jpg).

Layout: two landscape group photos on the top row, three portraits below.
Photos come from the ACCESS-Hive Forum; scripts/data/hackathon-photos.tsv
lists each photo's source post and who posted it, in panel order. Download
them into a folder (named as in the `file` column) and pass that folder as
the first argument.
"""
import csv
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = Path(__file__).parent
WIDTH = 2400  # pixels
GAP = 16
TOP_H = round((WIDTH - GAP) / 2 / 1.5)  # two 3:2 cells
BOT_W = round((WIDTH - 2 * GAP) / 3)
BOT_H = round(BOT_W * 4 / 3)  # three 3:4 cells


def fill(im, w, h, top_frac):
    """Scale im to cover a w x h cell and crop; top_frac sets the vertical offset."""
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x0 = (im.width - w) // 2
    y0 = min(round(top_frac * im.height), im.height - h)
    return im.crop((x0, y0, x0 + w, y0 + h))


def main(photo_dir, out):
    rows = list(csv.DictReader(open(HERE / "data" / "hackathon-photos.tsv"), delimiter="\t"))
    assert len(rows) == 5
    cells = [(0, 0, (WIDTH - GAP) // 2, TOP_H),
             ((WIDTH - GAP) // 2 + GAP, 0, WIDTH - (WIDTH - GAP) // 2 - GAP, TOP_H)]
    cells += [(k * (BOT_W + GAP), TOP_H + GAP, BOT_W, BOT_H) for k in range(3)]
    canvas = Image.new("RGB", (WIDTH, TOP_H + GAP + BOT_H), "white")
    draw = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 56)
    except OSError:
        font = ImageFont.load_default()
    for k, (r, (x, y, w, h)) in enumerate(zip(rows, cells)):
        im = ImageOps.exif_transpose(Image.open(Path(photo_dir) / r["file"])).convert("RGB")
        canvas.paste(fill(im, w, h, float(r["crop_top"])), (x, y))
        label = f"({'abcde'[k]})"
        draw.rectangle(draw.textbbox((x + 24, y + 20), label, font=font), fill="white")
        draw.text((x + 24, y + 20), label, fill="black", font=font)
    canvas.save(out, quality=90)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "hackathon-collage.jpg")
