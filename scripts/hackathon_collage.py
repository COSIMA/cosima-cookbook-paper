"""Build the hackathon dress-up photo collage (hackathon-collage.jpg).

Layout: two photos on the top row and three portraits below, all rows
filling the same width. Photos come from the ACCESS-Hive Forum;
scripts/data/hackathon-photos.tsv lists each photo's source post and who
posted it, in panel order, plus a horizontal crop window (x0, x1 as
fractions of the width) and the cell aspect ratio (width/height). Download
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
ROWS = [2, 3]  # photos per row


def fill(im, w, h, top_frac):
    """Scale im to cover a w x h cell and crop; top_frac sets the vertical offset."""
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x0 = (im.width - w) // 2
    y0 = min(round(top_frac * im.height), im.height - h)
    return im.crop((x0, y0, x0 + w, y0 + h))


def main(photo_dir, out):
    rows = list(csv.DictReader(open(HERE / "data" / "hackathon-photos.tsv"), delimiter="\t"))
    assert len(rows) == sum(ROWS)
    # cell sizes: each row has one height, cells keep their aspect ratios
    cells, y, k = [], 0, 0
    for n in ROWS:
        aspects = [float(r["aspect"]) for r in rows[k:k + n]]
        h = round((WIDTH - (n - 1) * GAP) / sum(aspects))
        x = 0
        for j, a in enumerate(aspects):
            w = WIDTH - x if j == n - 1 else round(a * h)
            cells.append((x, y, w, h))
            x += w + GAP
        y += h + GAP
        k += n
    canvas = Image.new("RGB", (WIDTH, y - GAP), "white")
    draw = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 56)
    except OSError:
        font = ImageFont.load_default()
    for k, (r, (x, y, w, h)) in enumerate(zip(rows, cells)):
        im = ImageOps.exif_transpose(Image.open(Path(photo_dir) / r["file"])).convert("RGB")
        im = im.crop((round(float(r["x0"]) * im.width), 0, round(float(r["x1"]) * im.width), im.height))
        canvas.paste(fill(im, w, h, float(r["crop_top"])), (x, y))
        label = f"({'abcdefgh'[k]})"
        draw.rectangle(draw.textbbox((x + 24, y + 20), label, font=font), fill="white")
        draw.text((x + 24, y + 20), label, fill="black", font=font)
    canvas.save(out, quality=90)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "hackathon-collage.jpg")
