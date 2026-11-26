#!/usr/bin/env python3
"""Build the site's responsive WebP images from the masters in assets/raw/.

Each image is exported at a few widths (never upscaled) as
assets/img/<name>-<width>.webp, so pages can serve the smallest file a
screen needs through srcset. Run from the repository root:

    python3 tools/build-images.py

Requires Pillow with WebP support (pip install pillow).
"""
from pathlib import Path
from PIL import Image, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "assets" / "raw"
OUT = ROOT / "assets" / "img"

# name: (source, widths, quality[, grain-smoothing radius])
# Smoothing removes film grain from textures, which WebP otherwise spends
# most of its bytes on; it is invisible at display size.
IMAGES = {
    # home hero slides (full-bleed background) and carousel thumbnails
    "hero-portrait":    ("masters/hero-portrait.webp",    [640, 940], 62),
    "chrome-1":         ("masters/chrome-1.webp",         [640, 1280], 50, 1.4),
    "work-street":      ("masters/work-street.webp",      [640, 1280], 58),
    "hero-thumb":       ("masters/hero-thumb.webp",       [440], 62),
    "chrome-2":         ("masters/chrome-2.webp",         [440, 960], 48, 1.4),
    "work-street-tall": ("masters/work-street-tall.webp", [440], 60),
    # home about + services
    "portrait-acrylic": ("masters/portrait-acrylic.webp", [640, 1024, 1400], 60),
    "pill-saas":        ("masters/pill-saas.webp",        [160], 70),
    "service-web":      ("service-web.jpg",               [640, 1000], 60),
    "service-ux":       ("service-ux.jpg",                [640], 62),
    "service-saas":     ("service-saas.jpg",              [640, 1000], 60),
    "service-mobile":   ("service-mobile.jpg",            [640, 1000], 58),
    "service-brand":    ("service-brand.jpg",             [640, 1000], 58),
    # about page
    "portrait-smile":   ("masters/portrait-smile.webp",   [640, 834], 62),
    "portrait-sunlit":  ("masters/portrait-sunlit.webp",  [640, 933], 60),
    "city-aerial":      ("masters/city-aerial.webp",      [480, 800], 54, 0.6),
}


def build(name, src, widths, quality, smooth=0):
    im = ImageOps.exif_transpose(Image.open(RAW / src)).convert("RGB")
    made = []
    for w in widths:
        w = min(w, im.width)
        h = round(im.height * w / im.width)
        out = OUT / f"{name}-{w}.webp"
        img = im.resize((w, h), Image.LANCZOS)
        if smooth:
            img = img.filter(ImageFilter.GaussianBlur(smooth * w / 1000))
        img.save(out, "WEBP", quality=quality, method=6)
        made.append(f"{out.name} {out.stat().st_size // 1024}KB")
    print(f"{name:18} " + " · ".join(made))


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, spec in IMAGES.items():
        build(name, *spec)
