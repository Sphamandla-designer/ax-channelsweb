#!/usr/bin/env python3
"""Build the site icons from the AX-Channels® wordmark.

"AX" is outlined from the site's own Archivo (700, 122% wide), so the icon
never depends on the visitor's fonts, and set in white on black with the
signal-red dot (DESIGN.md §2.1). Outputs, at the repository root:

  favicon.svg            vector icon for modern browsers
  favicon.ico            16, 32 and 48 px, for older browsers and crawlers
  apple-touch-icon.png   180 px, square (iOS rounds the corners itself)
  icon-192.png, icon-512.png       web app manifest icons
  icon-maskable-512.png  the same with a safe zone, for Android adaptive icons

Run from the repository root:  python3 tools/build-icons.py
Needs fontTools with brotli (pip install fonttools brotli), Pillow and
Playwright with Chromium (to render the PNG sizes).
"""
import io
import subprocess
import sys
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / "assets/fonts/archivo-latin.woff2"
BLACK, WHITE, RED = "#0a0a0a", "#f2f2f2", "#e0301e"


def wordmark_path(text="AX"):
    font = TTFont(FONT)
    if "fvar" in font:
        from fontTools.varLib import instancer
        axes = {a.axisTag: a for a in font["fvar"].axes}
        loc = {}
        if "wght" in axes:
            loc["wght"] = max(axes["wght"].minValue, min(700, axes["wght"].maxValue))
        if "wdth" in axes:
            loc["wdth"] = max(axes["wdth"].minValue, min(122, axes["wdth"].maxValue))
        font = instancer.instantiateVariableFont(font, loc)
    gs, cmap, hmtx = font.getGlyphSet(), font.getBestCmap(), font["hmtx"]
    pen, bounds, x = SVGPathPen(gs), BoundsPen(gs), 0
    for ch in text:
        name = cmap[ord(ch)]
        # font units, y up -> flip to SVG y down
        gs[name].draw(TransformPen(pen, (1, 0, 0, -1, x, 0)))
        gs[name].draw(TransformPen(bounds, (1, 0, 0, -1, x, 0)))
        x += hmtx[name][0] - 40  # tighten the pair slightly, as in the wordmark
    return pen.getCommands(), bounds.bounds


def svg(size_box=64, pad=0.2, rounded=True):
    d, (x0, y0, x1, y1) = wordmark_path()
    w, h = x1 - x0, y1 - y0
    inner = size_box * (1 - 2 * pad)
    s = inner / w
    tx = (size_box - w * s) / 2 - x0 * s - size_box * 0.035
    ty = (size_box - h * s) / 2 - y0 * s
    r = size_box * 0.1875 if rounded else 0
    dot = size_box * 0.048
    cx = tx + x1 * s + dot * 1.7
    cy = ty + y1 * s - dot
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size_box} {size_box}">'
            f'<rect width="{size_box}" height="{size_box}" rx="{r:.2f}" fill="{BLACK}"/>'
            f'<path transform="translate({tx:.3f} {ty:.3f}) scale({s:.5f})" fill="{WHITE}" d="{d}"/>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{dot:.2f}" fill="{RED}"/></svg>')


def render(markup, px):
    """SVG markup -> PNG bytes at px x px, through Chromium."""
    js = r"""
const { chromium } = require('playwright');
(async () => {
  const [markup, px] = [process.argv[1], +process.argv[2]];
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: px, height: px }, deviceScaleFactor: 1 });
  await p.setContent(`<style>html,body{margin:0;background:transparent}svg{display:block;width:${px}px;height:${px}px}</style>${markup}`);
  process.stdout.write(await p.screenshot({ omitBackground: true, type: 'png' }));
  await b.close();
})();
"""
    out = subprocess.run(["node", "-e", js, markup, str(px)], capture_output=True, check=True)
    return out.stdout


def main():
    (ROOT / "favicon.svg").write_text(svg() + "\n")
    square = svg(rounded=False)
    maskable = svg(pad=0.3, rounded=False)  # wordmark inside the 80% safe zone
    sizes = {}
    for px in (16, 32, 48):
        sizes[px] = Image.open(io.BytesIO(render(svg(), px))).convert("RGBA")
    sizes[48].save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)], append_images=[sizes[16], sizes[32]])
    for name, markup, px in (("apple-touch-icon.png", square, 180), ("icon-192.png", svg(), 192),
                             ("icon-512.png", svg(), 512), ("icon-maskable-512.png", maskable, 512)):
        Image.open(io.BytesIO(render(markup, px))).save(ROOT / name, optimize=True)
    for f in ("favicon.svg", "favicon.ico", "apple-touch-icon.png", "icon-192.png", "icon-512.png", "icon-maskable-512.png"):
        print(f, f"{(ROOT / f).stat().st_size / 1024:.1f}KB")


if __name__ == "__main__":
    sys.exit(main())
