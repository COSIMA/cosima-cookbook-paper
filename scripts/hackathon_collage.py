"""Build the 2x2 hackathon dress-up photo collage (hackathon-collage.jpg).

Photos come from the ACCESS-Hive Forum; see scripts/data/hackathon-photos.tsv
for each photo's source post and who posted it. Download them into a folder
and pass that folder as the first argument.
"""
import csv
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = Path(__file__).parent
CELL_W, CELL_H = 1200, 900  # 4:3 cells
GAP = 16


def crop_cell(im, top_frac):
    """Scale to fill a 4:3 cell; for tall photos keep the band starting at top_frac."""
    s = max(CELL_W / im.width, CELL_H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x0 = (im.width - CELL_W) // 2
    y0 = min(round(top_frac * im.height), im.height - CELL_H)
    return im.crop((x0, y0, x0 + CELL_W, y0 + CELL_H))


def main(photo_dir, out):
    rows = list(csv.DictReader(open(HERE / "data" / "hackathon-photos.tsv"), delimiter="\t"))
    canvas = Image.new("RGB", (2 * CELL_W + GAP, 2 * CELL_H + GAP), "white")
    draw = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 56)
    except OSError:
        font = ImageFont.load_default()
    for k, r in enumerate(rows):
        im = ImageOps.exif_transpose(Image.open(Path(photo_dir) / r["file"])).convert("RGB")
        cell = crop_cell(im, float(r["crop_top"]))
        x, y = (k % 2) * (CELL_W + GAP), (k // 2) * (CELL_H + GAP)
        canvas.paste(cell, (x, y))
        label = f"({'abcd'[k]})"
        tx, ty = x + 24, y + 20
        draw.rectangle(draw.textbbox((tx, ty), label, font=font), fill="white")
        draw.text((tx, ty), label, fill="black", font=font)
    canvas.save(out, quality=90)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "hackathon-collage.jpg")
