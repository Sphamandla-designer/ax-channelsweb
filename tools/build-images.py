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
# Quality is set high (78-90) so photographs stay crisp on high-density screens.
# Smoothing removes film grain from textures, which WebP otherwise spends
# most of its bytes on; it is invisible at display size.
IMAGES = {
    # FINOS case study (work/finos.html only): laptop mockups, 4:3
    "finos-command":      ("finos/Mockup 18.png",        [800, 1400, 2000], 78),
    "finos-cashflow":     ("finos/Mockup 16.png",        [800, 1400], 84),
    "finos-scenario":     ("finos/Mockup 19.png",        [800, 1400], 84),
    "finos-decision":     ("finos/Mockup 28.png",        [800, 1400, 2000], 84),
    "finos-transactions": ("finos/Mockup Ribbon 10.png", [800, 1400], 84),
    "finos-risk":         ("finos/Mockup Ribbon 11.png", [800, 1400], 84),
    "finos-investments":  ("finos/Mockup Scene 4.png",   [800, 1400], 78),
    # home page: genuine interface captures (see assets/raw/captures/README.md)
    "home-finos-command":   ("captures/finos-ui-command.png",   [960, 1600, 2400], 86),
    "home-finos-decision":  ("captures/finos-ui-decision.png",  [960, 1600], 76),
    "home-finos-mobile":    ("captures/finos-ui-mobile.png",    [360, 560], 78),
    "home-ax-site":         ("captures/ax-site-web.png",        [800, 1200], 74),
    # Driver app case study (work/fleet-driver-app.html): real prototype screens, sample data,
    # client mark and name removed (see assets/raw/captures/README.md); shown in a CSS phone frame
    "fleet-signin":   ("captures/fleet-signin.png",   [700, 1400], 82),
    "fleet-jobs":     ("captures/fleet-jobs.png",     [700, 1400], 82),
    "fleet-job":      ("captures/fleet-job.png",      [700, 1400], 82),
    "fleet-driving":  ("captures/fleet-driving.png",  [700, 1400], 82),
    "fleet-signoff":  ("captures/fleet-signoff.png",  [700, 1400], 82),
    "fleet-history":  ("captures/fleet-history.png",  [700, 1400], 82),
    # home interlude ("Johannesburg · Ermelo") and About "Where we work"
    "city-aerial":      ("aerial-shot-urban-city-black-white.jpg", [480, 800, 1200, 1600, 2176], 62, 0.8),
    # home mockup slider (owner's mockups, 4:3); the FINOS ones reuse finos-* above
    "mk-cmaxx-web":     ("mockups/cmaxx-web.png",     [640, 1200], 80),
    "mk-logistics-web": ("mockups/logistics-web.png", [640, 1200], 80),
    "mk-fleet-app":     ("mockups/fleet-app.png",     [640, 1200], 80),
    "mk-fashion-web":   ("mockups/fashion-web.png",   [640, 1200], 80),
    "mk-phone-web":     ("mockups/phone-web.png",     [640, 1200], 80),
    "mk-bank-app":      ("mockups/bank-app.png",      [640, 1200], 80),
    "mk-coach-app":     ("mockups/coach-app.png",     [640, 1200], 80),
    "mk-property-app":  ("mockups/property-app.png",  [640, 1000], 82),
    "mk-cmaxx-mobile":  ("mockups/cmaxx-mobile.png",  [640, 1000], 82),
    "mk-studio-web":    ("mockups/studio-web.png",    [640, 1200], 80),
    # About hero: the team cutout (transparent background, kept), on the red stage
    "about-team":       ("about/team.png",            [560, 900, 1239], 84),
    # Contact section: the owner's dotted texture, softened so WebP stays small
    "contact-dots":     ("contact-dots.jpg",          [900, 1600], 70, 0.4),
}

# Keep the alpha channel (cutouts).
ALPHA = {"about-team"}

# Crop to 4:3 (centre) before resizing, so every slider card has the same frame.
CROP_43 = {"mk-coach-app", "mk-fleet-app"}
# Duotone grade: shadows to near-black, mid-tones to the signal red, highlights to warm white.
DUOTONE = {}  # name: (black, mid, white), e.g. ("#0a0a0a", "#b8200f", "#f4ece9")


# Images to mirror horizontally (none at present).
MIRROR = set()


def build(name, src, widths, quality, smooth=0):
    im = ImageOps.exif_transpose(Image.open(RAW / src)).convert("RGBA" if name in ALPHA else "RGB")
    if name in MIRROR:
        im = ImageOps.mirror(im)
    if name in CROP_43 and abs(im.width / im.height - 4 / 3) > 0.01:
        if im.width / im.height > 4 / 3:
            w = round(im.height * 4 / 3); x = (im.width - w) // 2
            im = im.crop((x, 0, x + w, im.height))
        else:
            h = round(im.width * 3 / 4); y = (im.height - h) // 2
            im = im.crop((0, y, im.width, y + h))
    if name in DUOTONE:
        black, mid, white = DUOTONE[name]
        im = ImageOps.colorize(ImageOps.autocontrast(im.convert("L"), cutoff=1), black=black, mid=mid, white=white, midpoint=110)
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
