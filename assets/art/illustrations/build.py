#!/usr/bin/env python3
"""Build the AX-Channels line illustrations for the site.

The owner supplied the drawn illustrations as SVG files (src/<stem>-dark.svg and
src/<stem>-light.svg). The generator that drew them is not in the repository, so
this script post-processes those files instead of redrawing them. It never edits
the drawing by hand; every change below is a rule applied to every file.

Outputs, in svg/:
  <stem>.svg        themeable: strokes and fills use currentColor with an opacity,
                    the background is transparent, panels use var(--illo-panel)
                    and occluding shapes var(--illo-bg). Inline it and it takes
                    the colour of the section it sits in.
  <stem>-dark.svg   the original colours on black, for <img> fallbacks
  <stem>-light.svg  the original colours on paper

Every output gets the animation hooks assets/js/illustrations.js uses:
  g.ch-bundle[data-order]  one bundle of carriers, ordered left to right
  path.ch / path.ch-core   carrier lines; the brightest one in a bundle is the core
  .ui                      frame strokes (windows, phone, cards, rings, bubble)
  line.bar                 text bars and skeleton rows (scale from the left end)
  .dot                     dots
  circle.ring[data-gate]   process-gates rings, 0-4
and ids prefixed with the file stem, so several inline SVGs never collide.

Size: coordinates are rounded to whole pixels and each carrier is reduced to the
fewest points that stay within 0.45 px of the original line (Ramer-Douglas-Peucker),
which is invisible at 1600 px wide. Where a bundle is redrawn inside several clip
paths (work-gallery) it is defined once and reused with <use>.

Art rules applied here (DESIGN.md §8.6):
  process-gates  rings scaled to radius 70 (inner) and 82 (outer); labels 28-34 px
Not possible without the generator, and left as drawn: the two-cities merge seam,
the brand-mark pinch and the work-gallery route through the bottom-left frame.

Run from the repository root:  python3 assets/art/illustrations/build.py
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC, OUT = HERE / "src", HERE / "svg"
NS = "http://www.w3.org/2000/svg"
XLINK = "http://www.w3.org/1999/xlink"
N = "{%s}" % NS
ET.register_namespace("", NS)
RGBA = re.compile(r"rgba\(\s*(\d+),\s*(\d+),\s*(\d+),\s*([\d.]+)\)")
BG = {"#0b0b0c", "#e3e3e3"}          # page backgrounds of the dark and light files
PANEL = {"#141416", "#d8d8d9"}       # panel fills
SWATCHES = {"#0b0b0c", "#2a2a2e", "#8c8c92", "#e3e3e3", "#1b1b20", "#55555a", "#c8c8cc", "#f2f2f2"}
EPS = 0.45


# ---------------------------------------------------------------- geometry
def rdp(pts, eps):
    if len(pts) < 3:
        return pts
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        (x1, y1), (x2, y2) = pts[a], pts[b]
        dx, dy = x2 - x1, y2 - y1
        norm = (dx * dx + dy * dy) ** 0.5 or 1e-9
        idx, dmax = -1, 0.0
        for i in range(a + 1, b):
            x0, y0 = pts[i]
            d = abs(dy * x0 - dx * y0 + x2 * y1 - y2 * x1) / norm
            if d > dmax:
                idx, dmax = i, d
        if dmax > eps and idx > 0:
            keep[idx] = True
            stack += [(a, idx), (idx, b)]
    return [p for p, k in zip(pts, keep) if k]


def slim_path(d):
    """'M x,y L x,y ...' polyline -> rounded, simplified 'M x y L...'."""
    if not re.fullmatch(r"[ML\d\s.,-]+", d):
        return re.sub(r"-?\d+\.\d+", lambda m: str(round(float(m.group()))), d)
    out = []
    for sub in re.split(r"(?=M)", d.strip()):
        if not sub.strip():
            continue
        nums = [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?", sub)]
        pts = list(zip(nums[0::2], nums[1::2]))
        pts = rdp(pts, EPS)
        r = []
        for x, y in pts:
            p = (round(x), round(y))
            if not r or r[-1] != p:
                r.append(p)
        if len(r) == 1:
            r.append(r[0])
        out.append("M" + "L".join(f"{x} {y}" for x, y in r))
    return "".join(out)


def first_x(d):
    m = re.match(r"M\s*(-?[\d.]+)", d)
    return float(m.group(1)) if m else 0.0


def num(v):
    f = float(v)
    return str(int(f)) if abs(f - round(f)) < 0.01 else f"{f:.2f}".rstrip("0").rstrip(".")


def alpha(a):
    a = float(a)
    return None if a >= 0.995 else f"{a:.2f}".lstrip("0") or "0"


# ---------------------------------------------------------------- transform
def build(stem, variant):
    """variant: 'theme' (from the dark file), 'dark' or 'light'."""
    src = SRC / f"{stem}-{'dark' if variant == 'theme' else variant}.svg"
    tree = ET.parse(src)
    root = tree.getroot()
    theme = variant == "theme"
    pre = f"{stem}-"

    # ids: prefix with the stem
    for el in root.iter():
        if el.get("id"):
            el.set("id", pre + el.get("id"))
        for k in ("clip-path", "mask", "fill", "stroke"):
            v = el.get(k)
            if v and "url(#" in v:
                el.set(k, v.replace("url(#", "url(#" + pre))
        for k in ("href", "{%s}href" % XLINK):
            v = el.get(k)
            if v and v.startswith("#"):
                el.set(k, "#" + pre + v[1:])

    # root: scale by viewBox; class for styling
    for k in ("width", "height"):
        root.attrib.pop(k, None)
    root.set("class", f"illo illo--{stem}")
    root.set("focusable", "false")

    # background
    kids = list(root)
    for k in kids:
        if k.tag == N + "rect" and k.get("width") == "1600" and k.get("height") in ("1000", "630") and not k.get("x"):
            if theme:
                root.remove(k)
            break

    def classify(el):
        tag = el.tag.replace(N, "")
        cls = []
        stroke, fill = el.get("stroke"), el.get("fill")
        if tag == "path" and stroke and (fill in (None, "none")):
            cls.append("ch")
        elif tag in ("rect", "circle", "path") and stroke:
            cls.append("ui")
        elif tag == "line":
            cls.append("bar" if el.get("stroke-linecap") == "round" else "ui")
        elif tag == "circle" and fill and fill != "none":
            cls.append("dot")
        elif tag == "text":
            cls.append("illo-tx")  # not "label": the site already styles .label
        if cls:
            el.set("class", " ".join(cls))

    for el in root.iter():
        classify(el)

    # colours
    if theme:
        for el in root.iter():
            for attr, op in (("stroke", "stroke-opacity"), ("fill", "fill-opacity")):
                v = el.get(attr)
                if not v:
                    continue
                m = RGBA.fullmatch(v.replace(" ", ""))
                if m:
                    el.set(attr, "currentColor")
                    a = alpha(m.group(4))
                    if a:
                        el.set(op, a)
                    continue
                lv = v.lower()
                # the four palette squares are a fixed greyscale; everything else follows the theme
                swatch = stem == "svc-brand" and el.tag == N + "rect" and lv in SWATCHES and el.get("width") == "104"
                if attr == "fill" and not swatch:
                    if lv in PANEL:
                        el.set("fill", "var(--illo-panel)")
                    elif lv in BG:
                        el.set("fill", "var(--illo-bg)")

    # numbers: round geometry
    for el in root.iter():
        if el.tag == N + "path" and el.get("d"):
            el.set("d", slim_path(el.get("d")))
        for k in ("x", "y", "x1", "y1", "x2", "y2", "cx", "cy", "r", "rx", "width", "height", "stroke-width"):
            if el.get(k):
                el.set(k, num(el.get(k)))

    # bundles: every group of carriers, ordered left to right
    groups = [g for g in root.iter(N + "g") if any(c.tag == N + "path" and "ch" in (c.get("class") or "").split() for c in g)]
    starts = []
    for g in groups:
        paths = [c for c in g if c.tag == N + "path"]
        xs = [first_x(p.get("d")) for p in paths]
        starts.append(sum(xs) / len(xs))
        # the brightest (then widest) carrier is the core
        def key(p):
            m = RGBA.fullmatch((p.get("stroke") or "").replace(" ", ""))
            a = float(p.get("stroke-opacity") or (m.group(4) if m else 1))
            return (a, float(p.get("stroke-width") or 1))
        core = max(paths, key=key)
        core.set("class", "ch ch-core")
    order = sorted(range(len(groups)), key=lambda i: starts[i])
    for n, i in enumerate(order):
        g = groups[i]
        g.set("class", "ch-bundle")
        g.set("data-order", str(n))

    # repeated bundles inside clip paths: define once, reuse with <use>
    clip_groups = [g for g in groups if g.get("clip-path")]
    sigs = {}
    for g in clip_groups:
        sig = tuple((c.get("d"), c.get("stroke"), c.get("stroke-opacity"), c.get("stroke-width")) for c in g)
        sigs.setdefault(sig, []).append(g)
    defs = root.find(N + "defs")
    if defs is None:
        defs = ET.Element(N + "defs")
        root.insert(1, defs)
    for k, (sig, gs) in enumerate(sigs.items()):
        if len(gs) < 2:
            continue
        shared = ET.SubElement(defs, N + "g", {"id": f"{pre}bundle{k}"})
        for c in list(gs[0]):
            shared.append(c)
        for g in gs:
            for c in list(g):
                g.remove(c)
            ET.SubElement(g, N + "use", {"href": f"#{pre}bundle{k}"})

    # process-gates: larger rings and labels, numbered for the scroll glint
    if stem == "process-gates":
        circles = [c for c in root.iter(N + "circle")]
        rs = sorted({float(c.get("r")) for c in circles})
        scale = {r: (70 if r == rs[0] else 82) for r in rs}
        centres = sorted({float(c.get("cx")) for c in circles})
        for c in circles:
            c.set("r", str(scale[float(c.get("r"))]))
            c.set("class", "ui ring")
            c.set("data-gate", str(centres.index(float(c.get("cx")))))
        for t in root.iter(N + "text"):
            fs = float(t.get("font-size"))
            t.set("font-size", "34" if fs >= 30 else "28")
            y = float(t.get("y"))
            t.set("y", num(y + (24 if fs >= 30 else 36)))

    xml = ET.tostring(root, encoding="unicode")
    xml = re.sub(r">\s+<", "><", xml)
    return xml


def main():
    OUT.mkdir(exist_ok=True)
    stems = sorted({p.name.rsplit("-", 1)[0] for p in SRC.glob("*-dark.svg")})
    only = sys.argv[1:]
    for stem in stems:
        if only and stem not in only:
            continue
        sizes = []
        for variant in ("theme", "dark", "light"):
            if variant == "light" and not (SRC / f"{stem}-light.svg").exists():
                continue
            name = f"{stem}.svg" if variant == "theme" else f"{stem}-{variant}.svg"
            (OUT / name).write_text(build(stem, variant))
            sizes.append(f"{name} {(OUT / name).stat().st_size / 1024:.1f}KB")
        print(" · ".join(sizes))


if __name__ == "__main__":
    main()
