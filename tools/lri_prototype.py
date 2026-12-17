#!/usr/bin/env python3
"""Make the public LRI Fleet prototype (work/lri-prototype.html) from the bundle the owner exports.

    python3 tools/lri_prototype.py "path/to/LRI Fleet Driver.html"

The bundle is published as given except for these edits, each checked so a new export that
moved things fails loudly instead of shipping a logo:

1. The client mark is removed: the sign-in header mark, the loading-screen mark (its circle
   stays, empty) and the bundle's own loading thumbnail. "LRI Fleet" as text stays.
2. DRIVER_BUILD is switched off, so the portfolio copy is the reviewer build: the phone frame
   on wide screens and the developer menu (tap "Version 3.0.0" five times) with "App versions",
   the 13 ready-made situations.

tools/build-pages.py then tags its <head> (title, noindex, icons) like the FINOS prototype.
All names, numbers, depots and routes in the prototype are fictional sample data.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "work/lri-prototype.html"

MARK = r'<path d=\"M37 29V67M45 29V67L62 29\"'
EDITS = [
    # sign-in header: drop the round mark, keep the "LRI Fleet" text beside it
    (r'<span style=\"width:28px;height:28px;border-radius:50%;background:var(--on-primary);color:var(--primary);'
     r'display:flex;align-items:center;justify-content:center\"><svg width=\"28\" height=\"28\" sc-camel-view-box=\"0 0 96 96\">'
     r'<path d=\"M37 29V67M45 29V67L62 29\" stroke=\"currentColor\" stroke-width=\"7\" fill=\"none\"><\u002Fpath><\u002Fsvg><\u002Fspan>\n        ',
     ""),
    # loading screen: the pulsing circle stays, without the mark inside it
    (r'<path d=\"M37 29V67M45 29V67L62 29\" stroke=\"currentColor\" stroke-width=\"2.6\" fill=\"none\" stroke-linecap=\"square\"><\u002Fpath>',
     ""),
    # the bundle's loading thumbnail (plain HTML, outside the template)
    ('<path d="M70 62V98M78 62V98L94 62" stroke="#111418" stroke-width="5" fill="none"></path>', ""),
    # reviewer build
    ("const DRIVER_BUILD = true;", "const DRIVER_BUILD = false;"),
]


def make(src):
    html = Path(src).read_text(encoding="utf-8")
    for old, new in EDITS:
        n = html.count(old)
        if n != 1:
            sys.exit(f"lri_prototype: expected one match, found {n}: {old[:70]}…")
        html = html.replace(old, new)
    for left in (MARK, "M70 62V98M78 62V98L94 62", "M37 29V67"):
        if left in html:
            sys.exit(f"lri_prototype: client mark still present ({left[:30]}…)")
    return html


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    OUT.write_text(make(sys.argv[1]), encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}")
