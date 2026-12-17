#!/usr/bin/env python3
"""AX-Channels® logo system, outlined from the site's own fonts (no font needed to display them).

Marks
  wordmark          AX-CHANNELS + red full stop + ®        (Archivo 700, 122% wide, as on the site)
  wordmark-tagline  the wordmark over "DIGITAL DESIGN & DEVELOPMENT STUDIO" (Inter 500, tracked)
  monogram          AX + red full stop
  badge             the monogram in a rounded square (app icon, avatar, favicon)
  lockup            badge + wordmark, side by side
  lockup-stacked    badge over the wordmark, centred

Colourways (not every mark has every one)
  black       ink #0a0a0a, red dot        on white or paper
  white       ink #ffffff, red dot        on black or dark photos
  red         ink and dot #e0301e         one-colour print on white
  mono-black  everything #0a0a0a          fax, stamps, engraving, one-colour print
  mono-white  everything #ffffff          on red, on photos, foil

Writes brand/logo/svg/*.svg; brand/build/render.js turns them into PNGs.
Run from the repository root:  python3 brand/build/logos.py
"""
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "brand/logo/svg"
BLACK, WHITE, PAPER, RED = "#0a0a0a", "#ffffff", "#f4f4f3", "#e0301e"

_fonts = {}


def font(name, **loc):
    key = (name, tuple(sorted(loc.items())))
    if key not in _fonts:
        f = TTFont(ROOT / f"assets/fonts/{name}-latin.woff2")
        if "fvar" in f and loc:
            f = instancer.instantiateVariableFont(f, loc)
        _fonts[key] = f
    return _fonts[key]


def outline(text, f, tracking=0, kern=None):
    """Text -> (svg path d, (x0, y0, x1, y1)) in font units, y down, baseline at 0."""
    gs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f["hmtx"]
    pen, bounds, x = SVGPathPen(gs), BoundsPen(gs), 0
    for i, ch in enumerate(text):
        g = cmap[ord(ch)]
        gs[g].draw(TransformPen(pen, (1, 0, 0, -1, x, 0)))
        gs[g].draw(TransformPen(bounds, (1, 0, 0, -1, x, 0)))
        x += hmtx[g][0] + tracking + (kern or {}).get(text[i:i + 2], 0)
    return pen.getCommands(), bounds.bounds


ARCHIVO = font("archivo", wdth=122)
INTER = font("inter", wght=500)
UPM = ARCHIVO["head"].unitsPerEm
CAP = ARCHIVO["OS/2"].sCapHeight or 700

# the wordmark: tracked +2% like the site's .tab--brand; the hyphen pulled in a touch
WM_D, WM_B = outline("AX-CHANNELS", ARCHIVO, tracking=0.02 * UPM, kern={"X-": -30, "-C": -30})
MG_D, MG_B = outline("AX", ARCHIVO, tracking=-40)
REG_D, REG_B = outline("®", ARCHIVO)
TAG_D, TAG_B = outline("DIGITAL DESIGN & DEVELOPMENT STUDIO", INTER, tracking=0.16 * UPM)

DOT_R = CAP * 0.11           # the red full stop: a circle, a little heavier than a period
DOT_GAP = CAP * 0.10


def mark_group(d, b, ink, dot, reg=True):
    """A word (+ dot, + ®) as SVG elements in font units; returns (elements, width, top, bottom)."""
    x0, y0, x1, y1 = b
    els = [f'<path fill="{ink}" d="{d}" transform="translate({-x0:.1f} 0)"/>']
    w = x1 - x0
    cx = w + DOT_GAP + DOT_R
    els.append(f'<circle cx="{cx:.1f}" cy="{-DOT_R:.1f}" r="{DOT_R:.1f}" fill="{dot}"/>')
    w = cx + DOT_R
    if reg:
        rs = 0.30                                   # ® at about a third of the cap height, top-aligned
        rx0, ry0, rx1, ry1 = REG_B
        tx = w + CAP * 0.06 - rx0 * rs
        ty = -CAP - ry0 * rs
        els.append(f'<path fill="{ink}" d="{REG_D}" transform="translate({tx:.1f} {ty:.1f}) scale({rs})"/>')
        w = tx + rx1 * rs
    return els, w, -CAP, 0


def svg_doc(els, x, y, w, h, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}" '
            f'role="img" aria-label="{title}"><title>{title}</title>{"".join(els)}</svg>\n')


def badge_els(size, bg, ink, dot, ox=0, oy=0, radius=0.1875):
    """Monogram centred in a rounded square of side `size` (font units) at (ox, oy)."""
    els, w, top, bot = mark_group(MG_D, MG_B, ink, dot, reg=False)
    s = size * 0.64 / w
    gh = (bot - top) * s
    tx = ox + (size - w * s) / 2
    ty = oy + (size + gh) / 2
    return [f'<rect x="{ox}" y="{oy}" width="{size}" height="{size}" rx="{size * radius:.1f}" fill="{bg}"/>',
            f'<g transform="translate({tx:.1f} {ty:.1f}) scale({s:.4f})">{"".join(els)}</g>']


COLOURS = {
    "black": (BLACK, RED), "white": (WHITE, RED), "red": (RED, RED),
    "mono-black": (BLACK, BLACK), "mono-white": (WHITE, WHITE),
}
BADGES = {  # name: (square, ink, dot)
    "black": (BLACK, WHITE, RED), "white": (WHITE, BLACK, RED), "red": (RED, WHITE, BLACK), "paper": (PAPER, BLACK, RED),
}


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    files = []

    def save(name, doc):
        (OUT / f"{name}.svg").write_text(doc)
        files.append(name)

    pad = CAP * 0.0
    for c, (ink, dot) in COLOURS.items():
        # wordmark
        els, w, top, bot = mark_group(WM_D, WM_B, ink, dot)
        save(f"ax-channels-wordmark-{c}", svg_doc(els, -pad, top - pad, w + 2 * pad, bot - top + 2 * pad, "AX-Channels"))
        # wordmark + tagline: the tagline spans the word (without dot and ®)
        tx0, ty0, tx1, ty1 = TAG_B
        word_w = WM_B[2] - WM_B[0]
        ts = word_w / (tx1 - tx0)
        gap = CAP * 0.42
        tag = f'<path fill="{ink}" d="{TAG_D}" transform="translate({-tx0 * ts:.1f} {gap - ty0 * ts:.1f}) scale({ts:.4f})"/>'
        save(f"ax-channels-wordmark-tagline-{c}",
             svg_doc(els + [tag], 0, top, w, gap + (ty1 - ty0) * ts - top, "AX-Channels, digital design and development studio"))
        # monogram
        m, mw, mt, mb = mark_group(MG_D, MG_B, ink, dot, reg=False)
        save(f"ax-channels-monogram-{c}", svg_doc(m, 0, mt, mw, mb - mt, "AX-Channels"))

    for c, (bg, ink, dot) in BADGES.items():
        size = 1000
        save(f"ax-channels-badge-{c}", svg_doc(badge_els(size, bg, ink, dot), 0, 0, size, size, "AX-Channels"))
        # lockups use the badge at 1.9 cap heights, with the wordmark in the badge's ink-on-page colour
        page_ink = WHITE if c in ("black",) else BLACK
        page_ink = {"black": BLACK, "white": BLACK, "red": BLACK, "paper": BLACK}[c]
        for page, pink in (("on-light", page_ink), ("on-dark", WHITE)):
            if c == "white" and page == "on-light":
                continue  # a white square vanishes on white
            if c == "paper" and page == "on-light":
                continue
            bs = CAP * 2.1
            wm, ww, wt, wb = mark_group(WM_D, WM_B, pink, RED)
            # horizontal: badge, gap, wordmark vertically centred on the badge
            gx = bs + CAP * 0.7
            wy = bs / 2 + CAP / 2
            els = badge_els(bs, bg, ink, dot) + [f'<g transform="translate({gx:.1f} {wy:.1f})">{"".join(wm)}</g>']
            save(f"ax-channels-lockup-{c}-badge-{page}", svg_doc(els, 0, 0, gx + ww, bs, "AX-Channels"))
            # stacked: badge centred over the wordmark
            sx = (ww - bs) / 2
            sy = bs + CAP * 0.75 + CAP
            els = badge_els(bs, bg, ink, dot, ox=sx) + [f'<g transform="translate(0 {sy:.1f})">{"".join(wm)}</g>']
            save(f"ax-channels-lockup-stacked-{c}-badge-{page}", svg_doc(els, 0, 0, ww, sy, "AX-Channels"))
    return files


if __name__ == "__main__":
    fs = build()
    print(len(fs), "SVGs in", OUT.relative_to(ROOT))
