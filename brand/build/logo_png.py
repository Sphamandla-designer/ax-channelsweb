#!/usr/bin/env python3
"""PNG exports of every SVG in brand/logo/svg (transparent backgrounds).

Wide marks: 2400 px and 800 px wide.  Square badges: 1024, 512 and 180 px.
Run from the repository root after logos.py:  python3 brand/build/logo_png.py
"""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SVG = ROOT / "brand/logo/svg"
PNG = ROOT / "brand/logo/png"


def main():
    jobs = []
    for f in sorted(SVG.glob("*.svg")):
        x, y, w, h = map(float, re.search(r'viewBox="([^"]+)"', f.read_text()).group(1).split())
        sizes = [1024, 512, 180] if "badge-" in f.name and "lockup" not in f.name else [2400, 800]
        for px in sizes:
            if w >= h:
                W, H = px, px * h / w
            else:
                W, H = px * w / h, px
            jobs.append({"src": str(f), "out": str(PNG / f"{f.stem}-{px}.png"), "w": round(W), "h": round(H), "transparent": True})
    jf = ROOT / "brand/build/.jobs-logos.json"
    jf.write_text(json.dumps(jobs))
    subprocess.run(["node", str(ROOT / "brand/build/render.js"), str(jf)], check=True,
                   env={**__import__("os").environ, "NODE_PATH": subprocess.check_output(["npm", "root", "-g"], text=True).strip()})
    jf.unlink()


if __name__ == "__main__":
    main()
