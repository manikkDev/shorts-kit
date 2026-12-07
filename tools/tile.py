"""venv: audio (needs Pillow)

Tile PNG/JPG frames into one sheet.
    python tile.py <out.jpg> <cols> <tile_width> <img1> <img2> ...
"""
import argparse
import sys

from PIL import Image


def tile(out: str, cols: int, tw: int, paths: list) -> None:
    imgs = [Image.open(p).convert("RGB") for p in paths]
    th = round(tw * imgs[0].height / imgs[0].width)
    rows = (len(imgs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th), (0, 0, 0))
    for i, im in enumerate(imgs):
        sheet.paste(im.resize((tw, th), Image.LANCZOS), ((i % cols) * tw, (i // cols) * th))
    sheet.save(out, quality=88)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Tile PNG/JPG frames into one sheet.")
    ap.add_argument("out")
    ap.add_argument("cols", type=int)
    ap.add_argument("tile_width", type=int)
    ap.add_argument("images", nargs="+")
    a = ap.parse_args()
    tile(a.out, a.cols, a.tile_width, a.images)
    sys.exit(0)
