"""Make 16:9 publication thumbnails without cropping.

Reads every `image:` in _data/publications.yml and writes a padded copy to
assets/img/thumbs/<name>.png. Originals are never modified.
  - Plain-bordered images (diagrams) are padded with their edge color.
  - Busy-bordered images (photos) sit on a blurred, darkened copy of themselves.
Usage: python3 scripts/make_thumbs.py
"""
import os, re
from PIL import Image, ImageChops, ImageFilter, ImageStat, ImageEnhance

W, H = 640, 360          # 16:9, ~2.5x the displayed size for sharp retina screens
MARGIN = 0.0             # 0 = image touches the frame on two opposite sides
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets/img/thumbs")

def border_pixels(im, k=4):
    w, h = im.size
    strips = [im.crop((0, 0, w, k)), im.crop((0, h - k, w, h)),
              im.crop((0, 0, k, h)), im.crop((w - k, 0, w, h))]
    px = []
    for s in strips:
        px += list(s.getdata())
    return px

def trim(im, tol=24, keep=6):
    """Crop away a uniform border (e.g. white space baked into the figure)."""
    corner = im.getpixel((0, 0))
    bg = Image.new("RGB", im.size, corner)
    diff = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > tol else 0)
    box = diff.getbbox()
    if not box:
        return im
    l, t, r, b = box
    l, t = max(l - keep, 0), max(t - keep, 0)
    r, b = min(r + keep, im.width), min(b + keep, im.height)
    return im.crop((l, t, r, b))

def make(src, dst):
    im = Image.open(src)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
        im = Image.alpha_composite(bg, im)
    im = im.convert("RGB")
    im = trim(im)

    px = border_pixels(im)
    # Dominant border color = per-channel median; "plain" if most of the
    # border is close to it (diagrams with a few lines touching the edge).
    mean = tuple(sorted(c[i] for c in px)[len(px) // 2] for i in range(3))
    close = sum(1 for c in px if sum(abs(c[i] - mean[i]) for i in range(3)) < 45)
    plain = close / len(px) > 0.6

    if plain:   # mostly uniform border: extend it
        canvas = Image.new("RGB", (W, H), mean)
    else:             # photo: blurred fill
        r = max(W / im.width, H / im.height)
        fill = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
        l, t = (fill.width - W) // 2, (fill.height - H) // 2
        fill = fill.crop((l, t, l + W, t + H)).filter(ImageFilter.GaussianBlur(24))
        canvas = ImageEnhance.Brightness(fill).enhance(0.75)

    bw, bh = W * (1 - 2 * MARGIN), H * (1 - 2 * MARGIN)
    r = min(bw / im.width, bh / im.height)
    fg = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    canvas.paste(fg, ((W - fg.width) // 2, (H - fg.height) // 2))
    canvas.save(dst, optimize=True)
    return "edge" if plain else "blur"

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    yml = open(os.path.join(ROOT, "_data/publications.yml")).read()
    for path in re.findall(r"^\s*image:\s*(\S+)", yml, re.M):
        src = os.path.join(ROOT, path.lstrip("./"))
        name = os.path.splitext(os.path.basename(src))[0] + ".png"
        print(f"{make(src, os.path.join(OUT, name)):5s} {path} -> assets/img/thumbs/{name}")
