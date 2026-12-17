#!/usr/bin/env python3
"""Make the public driver-app prototype (work/fleet-prototype.html) from the bundle the owner exports.

    python3 tools/fleet_prototype.py "path/to/exported bundle.html"

The client project (Lash Ramush Investment) is shown without the client's logo and without the
product's name or the client's abbreviation. The bundle is published as given except for these
edits, each checked so a new export that moved things fails loudly instead of shipping them:

1. The client mark is removed: the sign-in header mark, the loading-screen mark (its circle
   stays, empty) and the bundle's own loading thumbnail.
2. The name is replaced everywhere, in the page and in the bundled script: the product name
   becomes "Fleet Driver", sample Driver IDs become DRV-12 and so on, the depot "Main Depot".
   The build stops if the abbreviation is left anywhere.
3. DRIVER_BUILD is switched off, so the portfolio copy is the reviewer build: the phone frame
   on wide screens and the developer menu (tap "Version 3.0.0" five times) with "App versions",
   the 13 ready-made situations.

tools/build-pages.py then tags its <head> (title, noindex, icons) like the FINOS prototype.
All names, numbers, depots and routes in the prototype are fictional sample data.
"""
import base64
import gzip
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "work/fleet-prototype.html"
NAME = "L" + "RI"  # the client's abbreviation: must not survive anywhere

MARK = r'<path d=\"M37 29V67M45 29V67L62 29\"'
EDITS = [
    # sign-in header: drop the round mark, keep the product-name text beside it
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

# The name, most specific first; applied to the page and to every bundled script.
RENAME = [
    (f"{NAME} Fleet", "Fleet Driver"),
    (f"{NAME} fleet desk", "Fleet desk"),
    (f"Your {NAME} driver account", "Your driver account"),
    (f"{NAME} Depot", "Main Depot"),
    (f"{NAME} transport jobs", "transport jobs"),
    (f"your {NAME} registration SMS", "your registration SMS"),
    (f"as soon as {NAME} adds them", "as soon as the fleet desk adds them"),
    (f"must reach {NAME} so", "must reach the fleet desk so"),
    (f"Sample number. {NAME} to confirm the real one.", "Sample number, not a real one."),
    (f"open question for {NAME}", "open question for the client"),
    (f"Restored {NAME} visual design", "Restored visual design"),
    (f"[{NAME} dev]", "[dev]"),
    (f"window.{NAME}", "window.FLEET"),
    (f"(?:{NAME})?", "(?:DRV)?"),
    (f"{NAME}-", "DRV-"),
]


def rename(text):
    for old, new in RENAME:
        text = text.replace(old, new)
    return text


def make(src):
    html = Path(src).read_text(encoding="utf-8")
    for old, new in EDITS:
        n = html.count(old)
        if n != 1:
            sys.exit(f"fleet_prototype: expected one match, found {n}: {old[:70]}…")
        html = html.replace(old, new)
    for left in (MARK, "M70 62V98M78 62V98L94 62", "M37 29V67"):
        if left in html:
            sys.exit(f"fleet_prototype: client mark still present ({left[:30]}…)")

    # bundled files: rename inside each text asset (gzip + base64 in the manifest)
    m = re.search(r'(<script type="__bundler/manifest">)(.*?)(</script>)', html, re.S)
    manifest = json.loads(m.group(2))
    for entry in manifest.values():
        if not (entry["mime"].startswith("text/") or "javascript" in entry["mime"] or "json" in entry["mime"]):
            continue
        raw = base64.b64decode(entry["data"])
        body = gzip.decompress(raw) if entry.get("compressed") else raw
        text = body.decode("utf-8")
        if NAME not in text:
            continue
        body = rename(text).encode("utf-8")
        entry["data"] = base64.b64encode(gzip.compress(body, mtime=0) if entry.get("compressed") else body).decode("ascii")
    before, after = rename(html[:m.start(2)]), rename(html[m.end(2):])
    html = before + json.dumps(manifest, separators=(",", ":")) + after

    # nothing may keep the name: the page outside the manifest (whose base64 can hold the
    # letters by chance), and every bundled text file once decoded
    for part in (before, after):
        if NAME in part:
            i = part.index(NAME)
            sys.exit(f"fleet_prototype: the name is still in the page: …{part[i - 40:i + 40]}…")
    for key, entry in manifest.items():
        raw = base64.b64decode(entry["data"])
        body = gzip.decompress(raw) if entry.get("compressed") else raw
        if NAME.encode() in body and not entry["mime"].startswith(("image/", "font/")):
            sys.exit(f"fleet_prototype: the name is still in bundled file {key} ({entry['mime']})")
    return html


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    OUT.write_text(make(sys.argv[1]), encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}")
