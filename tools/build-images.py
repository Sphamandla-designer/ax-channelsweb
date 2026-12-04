#!/usr/bin/env python3
"""Build the site's responsive WebP images from the masters in assets/raw/.

Each image is exported at a few widths (never upscaled) as
assets/img/<name>-<width>.webp, so pages can serve the smallest file a
screen needs through srcset. Run from the repository root:

    python3 tools/build-images.py              # everything
    python3 tools/build-images.py name [name]  # only these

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
    # home hero: the tall portrait in the middle column of the paper panel
    "hero-sunlit":      ("beautiful-african-woman-monochrome-portrait.jpg", [480, 720, 1000], 58),
    # home about + services
    "portrait-acrylic": ("masters/portrait-acrylic.webp", [640, 1024, 1400], 60),
    "service-web":      ("service-web.jpg",               [640, 1000], 60),
    "service-ux":       ("service-ux.jpg",                [640], 62),
    "service-saas":     ("service-saas.jpg",              [640, 1000], 60),
    "service-mobile":   ("service-mobile.jpg",            [640, 1000], 58),
    "service-brand":    ("service-brand.jpg",             [640, 1000], 58),
    # FINOS case study (work/finos.html only): laptop mockups, 4:3
    "finos-command":      ("finos/Mockup 18.png",        [800, 1400, 2000], 70),
    "finos-cashflow":     ("finos/Mockup 16.png",        [800, 1400], 70),
    "finos-scenario":     ("finos/Mockup 19.png",        [800, 1400], 70),
    "finos-decision":     ("finos/Mockup 28.png",        [800, 1400, 2000], 70),
    "finos-transactions": ("finos/Mockup Ribbon 10.png", [800, 1400], 72),
    "finos-risk":         ("finos/Mockup Ribbon 11.png", [800, 1400], 72),
    "finos-investments":  ("finos/Mockup Scene 4.png",   [800, 1400, 2000], 70),
    # home page: genuine interface captures (see assets/raw/captures/README.md)
    "home-finos-command":   ("captures/finos-ui-command.png",   [960, 1600], 76),
    "home-finos-decision":  ("captures/finos-ui-decision.png",  [960, 1600], 76),
    "home-finos-cashflow":  ("captures/finos-ui-cashflow.png",  [640, 1000], 76),
    "home-finos-portfolio": ("captures/finos-ui-portfolio.png", [640, 1000], 76),
    "home-finos-mobile":    ("captures/finos-ui-mobile.png",    [360, 560], 78),
    "home-ax-site":         ("captures/ax-site-web.png",        [800, 1200], 74),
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
    import sys
    only = sys.argv[1:]  # optional: build just these names, leaving every other file untouched
    for name, spec in IMAGES.items():
        if not only or name in only:
            build(name, *spec)
