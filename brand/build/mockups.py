#!/usr/bin/env python3
"""AX-Channels® brand mockups: the real artwork from brand/ placed in simple, lit CSS scenes.

No stock photos or third-party mockup files: every scene is CSS (3D transforms, gradients, shadows)
around the PNGs that materials.py and logo_png.py export, so the mockups always show current artwork.
Output: brand/mockups/*.jpg at 2400 x 1600 (JPEG 92).  Run after materials.py:  python3 brand/build/mockups.py
"""
import json
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BRAND = ROOT / "brand"
PAGES = BRAND / "build/.pages"
A = lambda p: (BRAND / p).as_uri()
LOGO = lambda n: A(f"logo/svg/ax-channels-{n}.svg")

# a fine paper/surface grain, generated once as an SVG turbulence tile
NOISE = ("data:image/svg+xml;utf8," + "<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'>"
         "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/>"
         "<feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .09 0'/></filter>"
         "<rect width='100%' height='100%' filter='url(%23n)'/></svg>")

BASE = f"""
@font-face {{ font-family: Inter; src: url({(ROOT / 'assets/fonts/inter-latin.woff2').as_uri()}) format('woff2'); font-weight: 100 900; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 1200px; height: 800px; overflow: hidden; font-family: Inter; }}
body {{ position: relative; }}
body::after {{ content: ""; position: absolute; inset: 0; background: url("{NOISE}"); pointer-events: none; z-index: 50; }}
.abs {{ position: absolute; }}
img {{ display: block; }}
.sh {{ box-shadow: 0 1px 1px rgba(0,0,0,.12), 0 6px 12px rgba(0,0,0,.12), 0 24px 48px -8px rgba(0,0,0,.28); }}
.gloss::before {{ content: ""; position: absolute; inset: 0; background: linear-gradient(115deg, rgba(255,255,255,.14), rgba(255,255,255,0) 42%, rgba(0,0,0,.08)); z-index: 2; pointer-events: none; }}
"""

SCENES = {}


def scene(name, bg, body, css=""):
    SCENES[name] = f"""<!doctype html><html><head><meta charset="utf-8"><style>{BASE}
body {{ background: {bg}; }}
{css}</style></head><body>{body}</body></html>"""


def build():
    # 1 brand book: hardcover, closed, plus an open spread lying behind
    scene("brand-book", "radial-gradient(120% 90% at 30% 20%, #ececea, #cfcfcb)", f"""
<div class="abs" style="left:560px;top:110px;width:520px;height:600px;transform:rotate(9deg);background:#f7f7f5;border-radius:3px" class="sh">
  <div class="abs" style="inset:0;box-shadow:0 30px 60px -10px rgba(0,0,0,.3);border-radius:3px"></div>
  <div class="abs" style="left:50%;top:0;bottom:0;width:30px;margin-left:-15px;background:linear-gradient(90deg,rgba(0,0,0,0),rgba(0,0,0,.14),rgba(0,0,0,0))"></div>
  <div class="abs" style="left:40px;top:50px;width:190px">
    <p style="font:600 9px Inter;letter-spacing:.04em;text-transform:uppercase;color:#e0301e">● 02 · Colour</p>
    <p style="font:600 28px/0.95 Inter;letter-spacing:-.05em;text-transform:uppercase;margin-top:12px">Black, white <span style="color:#e0301e">and one red.</span></p>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:26px">
      <i style="height:70px;background:#0a0a0a"></i><i style="height:70px;background:#e0301e"></i><i style="height:70px;background:#f4f4f3;box-shadow:inset 0 0 0 1px #ddd"></i><i style="height:70px;background:#fff;box-shadow:inset 0 0 0 1px #ddd"></i></div>
    <p style="font:400 8px/1.5 Inter;color:#55555a;margin-top:10px">#0A0A0A &nbsp; #E0301E &nbsp; #F4F4F3 &nbsp; #FFFFFF</p>
  </div>
  <div class="abs" style="right:40px;top:50px;width:190px;height:240px;background:#0a0a0a;display:grid;place-items:center">
    <img src="{LOGO('monogram-white')}" style="width:110px"></div>
  <div class="abs" style="right:40px;top:310px;width:190px;height:120px;background:#e0301e;display:grid;place-items:center">
    <img src="{LOGO('wordmark-mono-white')}" style="width:150px"></div>
</div>
<div class="abs" style="left:150px;top:130px;width:430px;height:580px;transform:rotate(-6deg)">
  <div class="abs" style="inset:0;background:#0a0a0a;border-radius:4px 10px 10px 4px;box-shadow:0 2px 2px rgba(0,0,0,.2),0 40px 70px -12px rgba(0,0,0,.5)"></div>
  <div class="abs" style="left:0;top:0;bottom:0;width:26px;background:linear-gradient(90deg,#000,#222 40%,#0a0a0a);border-radius:4px 0 0 4px"></div>
  <div class="abs" style="inset:0;background:linear-gradient(120deg,rgba(255,255,255,.10),rgba(255,255,255,0) 40%);border-radius:4px 10px 10px 4px"></div>
  <img class="abs" src="{LOGO('wordmark-tagline-white')}" style="left:62px;top:70px;width:300px">
  <p class="abs" style="left:62px;bottom:120px;font:600 46px/.9 Inter;letter-spacing:-.055em;color:#fff;text-transform:uppercase">Brand<br><span style="color:#e0301e">guidelines.</span></p>
  <p class="abs" style="left:62px;bottom:60px;font:500 11px Inter;color:#8a8a8e">Edition 01 · 2026</p>
</div>""")

    # 2 business cards: a stack plus fronts and backs fanned on stone
    scene("business-cards", "linear-gradient(160deg, #3b3b3d, #1d1d1f)", f"""
<img class="abs sh" src="{A('stationery/business-card-front-85x55mm-bleed.png')}" style="left:140px;top:190px;width:520px;transform:rotate(-14deg);clip-path:inset(3.3% 2.1%);border-radius:6px">
<img class="abs" src="{A('stationery/business-card-back-85x55mm-bleed.png')}" style="left:540px;top:300px;width:520px;transform:rotate(8deg);clip-path:inset(3.3% 2.1%);filter:drop-shadow(0 26px 30px rgba(0,0,0,.45))">
<img class="abs" src="{A('stationery/business-card-front-85x55mm-bleed.png')}" style="left:620px;top:60px;width:440px;transform:rotate(22deg);clip-path:inset(3.3% 2.1%);filter:drop-shadow(0 20px 26px rgba(0,0,0,.45))">""")

    # 3 stationery set: letterhead, envelope, compliments slip, cards, from above
    scene("stationery-set", "linear-gradient(150deg, #e9e9e6, #d2d2ce)", f"""
<img class="abs" src="{A('stationery/letterhead-a4.png')}" style="left:110px;top:60px;width:470px;transform:rotate(-4deg);filter:drop-shadow(0 18px 26px rgba(0,0,0,.22))">
<img class="abs" src="{A('stationery/envelope-dl.png')}" style="left:520px;top:80px;width:600px;transform:rotate(3deg);filter:drop-shadow(0 18px 26px rgba(0,0,0,.22))">
<img class="abs" src="{A('stationery/compliments-slip-dl.png')}" style="left:560px;top:380px;width:560px;transform:rotate(-2deg);filter:drop-shadow(0 18px 26px rgba(0,0,0,.22))">
<img class="abs" src="{A('stationery/business-card-front-85x55mm-bleed.png')}" style="left:330px;top:560px;width:260px;transform:rotate(10deg);clip-path:inset(3.3% 2.1%);filter:drop-shadow(0 12px 16px rgba(0,0,0,.3))">
<img class="abs" src="{A('stationery/business-card-back-85x55mm-bleed.png')}" style="left:120px;top:610px;width:260px;transform:rotate(-7deg);clip-path:inset(3.3% 2.1%);filter:drop-shadow(0 12px 16px rgba(0,0,0,.3))">""")

    # 4 flyers: front and back of the A5 flyer
    scene("flyer", "radial-gradient(100% 100% at 50% 0%, #f3f3f1, #d6d6d2)", f"""
<img class="abs" src="{A('marketing/flyer-a5-back-bleed.png')}" style="left:640px;top:70px;width:440px;transform:rotate(6deg);clip-path:inset(1.4% 2%);filter:drop-shadow(0 26px 34px rgba(0,0,0,.28))">
<img class="abs" src="{A('marketing/flyer-a5-front-bleed.png')}" style="left:180px;top:60px;width:460px;transform:rotate(-5deg);clip-path:inset(1.4% 2%);filter:drop-shadow(0 30px 40px rgba(0,0,0,.35))">""")

    # 5 billboard at dusk
    scene("billboard", "linear-gradient(180deg, #2a3442 0%, #6d6f7a 55%, #c9a98a 78%, #3a3a3c 78.2%, #26262a 100%)", f"""
<div class="abs" style="left:575px;top:430px;width:22px;height:330px;background:linear-gradient(90deg,#1a1a1c,#3a3a3e,#1a1a1c)"></div>
<div class="abs" style="left:160px;top:110px;width:860px;height:430px;background:#1b1b1d;padding:12px;box-shadow:0 40px 60px -20px rgba(0,0,0,.6)">
  <img src="{A('marketing/billboard-2to1-4000x2000.png')}" style="width:836px;height:418px">
  <div class="abs" style="inset:12px;background:radial-gradient(60% 80% at 50% -10%, rgba(255,240,210,.18), rgba(0,0,0,0) 70%)"></div></div>
{''.join(f'<div class="abs" style="left:{x}px;top:96px;width:30px;height:14px;background:#2b2b2e;border-radius:3px"></div>' for x in (280, 575, 870))}
<div class="abs" style="left:150px;top:540px;width:880px;height:10px;background:#111"></div>""")

    # 6 tote bag: natural canvas with a black screen print
    scene("tote-bag", "linear-gradient(150deg, #b9b2a6, #8c867c)", f"""
<svg class="abs" style="left:330px;top:40px" width="540" height="740" viewBox="0 0 540 740">
  <defs><linearGradient id="c" x1="0" x2="1"><stop offset="0" stop-color="#e9e2d3"/><stop offset=".5" stop-color="#f2ecdf"/><stop offset="1" stop-color="#ddd5c4"/></linearGradient>
  <filter id="s"><feDropShadow dx="0" dy="24" stdDeviation="22" flood-opacity=".35"/></filter></defs>
  <path d="M150 230 C150 40 390 40 390 230" fill="none" stroke="#d9d1c0" stroke-width="30" filter="url(#s)"/>
  <path d="M150 230 C150 40 390 40 390 230" fill="none" stroke="#e8e1d2" stroke-width="22"/>
  <path d="M40 220 H500 L518 720 H22 Z" fill="url(#c)" filter="url(#s)"/>
  <path d="M40 220 H500" stroke="#cfc6b3" stroke-width="3"/>
</svg>
<img class="abs" src="{LOGO('monogram-mono-black')}" style="left:470px;top:400px;width:260px;opacity:.9;mix-blend-mode:multiply">
<p class="abs" style="left:430px;top:540px;width:340px;text-align:center;font:600 22px/1 Inter;letter-spacing:-.04em;text-transform:uppercase;color:#141414;mix-blend-mode:multiply">Thoughtfully designed.</p>
<p class="abs" style="left:430px;top:690px;width:340px;text-align:center;font:500 12px Inter;letter-spacing:.04em;color:#141414;opacity:.8;mix-blend-mode:multiply">axchannels.co.za</p>""")

    # 7 roll-up banner in a room
    scene("rollup-banner", "linear-gradient(180deg, #ecebe8 0%, #e2e1dd 72%, #b7b3ab 72.2%, #a6a199 100%)", f"""
<div class="abs" style="left:470px;top:-10px;width:270px;height:740px;filter:drop-shadow(30px 20px 30px rgba(0,0,0,.22))">
  <img src="{A('marketing/rollup-banner-850x2000mm.png')}" style="width:270px;height:635px;object-fit:cover;object-position:top"></div>
<div class="abs" style="left:440px;top:625px;width:330px;height:34px;background:linear-gradient(180deg,#d9d9db,#8e8e92);border-radius:6px 6px 3px 3px;box-shadow:0 14px 18px -6px rgba(0,0,0,.4)"></div>
<div class="abs" style="left:150px;top:395px;width:220px;height:200px;background:#d7d3cb;border-radius:8px 8px 0 0;box-shadow:inset 0 -10px 0 rgba(0,0,0,.05)"></div>
<div class="abs" style="left:190px;top:595px;width:12px;height:70px;background:#8a857c"></div><div class="abs" style="left:318px;top:595px;width:12px;height:70px;background:#8a857c"></div>""")

    # 8 mug: a black ceramic cylinder with the white wordmark wrapped on it
    scene("mug", "linear-gradient(150deg, #f1efeb, #d8d5cf)", f"""
<div class="abs" style="left:350px;top:640px;width:460px;height:50px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.35),rgba(0,0,0,0))"></div>
<div class="abs" style="left:740px;top:300px;width:150px;height:230px;border:34px solid #121214;border-left:0;border-radius:0 110px 110px 0;box-shadow:inset -6px 0 10px rgba(255,255,255,.06)"></div>
<div class="abs" style="left:380px;top:200px;width:400px;height:460px;border-radius:0 0 34px 34px / 0 0 22px 22px;
  background:linear-gradient(90deg,#050506 0%,#1c1c1f 18%,#2c2c30 30%,#141416 52%,#0a0a0b 80%,#000 100%);overflow:hidden">
  <img class="abs" src="{LOGO('wordmark-white')}" style="left:70px;top:190px;width:250px;transform:perspective(500px) rotateY(-2deg)">
  <p class="abs" style="left:70px;top:236px;font:500 11px Inter;letter-spacing:.06em;color:#9a9aa0;text-transform:uppercase">Digital design &amp; development studio</p>
  <div class="abs" style="left:64px;top:0;bottom:0;width:28px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.14),rgba(255,255,255,0))"></div></div>
<div class="abs" style="left:380px;top:176px;width:400px;height:50px;border-radius:50%;background:#1a1a1d;box-shadow:inset 0 6px 14px rgba(0,0,0,.9)"></div>
<div class="abs" style="left:392px;top:184px;width:376px;height:36px;border-radius:50%;background:radial-gradient(#3b2416,#1b0f08)"></div>""")

    # 9 t-shirt: black tee, small chest mark
    scene("t-shirt", "linear-gradient(150deg, #e7e6e2, #c9c7c1)", f"""
<svg class="abs" style="left:250px;top:40px;filter:drop-shadow(0 30px 30px rgba(0,0,0,.35))" width="700" height="730" viewBox="0 0 700 730">
  <defs><linearGradient id="t" x1="0" x2="1"><stop offset="0" stop-color="#0c0c0d"/><stop offset=".45" stop-color="#1d1d20"/><stop offset="1" stop-color="#0b0b0c"/></linearGradient></defs>
  <path d="M250 20 C290 60 410 60 450 20 L600 80 L690 250 L580 300 L560 250 L560 720 H140 L140 250 L120 300 L10 250 L100 80 Z" fill="url(#t)"/>
  <path d="M250 20 C290 60 410 60 450 20" fill="none" stroke="#2a2a2e" stroke-width="12"/>
  <path d="M140 250 L140 720 M560 250 L560 720" stroke="rgba(255,255,255,.04)" stroke-width="2"/>
</svg>
<img class="abs" src="{LOGO('wordmark-white')}" style="left:420px;top:230px;width:150px;opacity:.94">
<img class="abs" src="{LOGO('monogram-white')}" style="left:640px;top:220px;width:56px;opacity:.94;display:none">""")

    # 10 office wall sign: dimensional letters on a concrete wall
    scene("wall-sign", "linear-gradient(180deg, #bdbcb8, #a9a7a2)", f"""
<div class="abs" style="inset:0;background:radial-gradient(70% 60% at 50% 30%, rgba(255,255,255,.35), rgba(255,255,255,0))"></div>
<div class="abs" style="left:0;right:0;top:720px;bottom:0;background:linear-gradient(180deg,#6f5c49,#4f4033)"></div>
<img class="abs" src="{LOGO('wordmark-black')}" style="left:200px;top:300px;width:800px;filter:drop-shadow(2px 3px 0 #2a2a2a) drop-shadow(6px 18px 14px rgba(0,0,0,.35))">
<p class="abs" style="left:200px;top:410px;font:500 18px Inter;letter-spacing:.3em;text-transform:uppercase;color:#2e2e30">Digital design &amp; development studio</p>""")

    # 11 phone with the Instagram post, on a desk
    scene("phone-social", "linear-gradient(150deg, #e2301f, #a3190d)", f"""
<div class="abs" style="left:420px;top:40px;width:360px;height:740px;border-radius:56px;background:#0b0b0c;padding:14px;box-shadow:0 0 0 2px #333 inset,0 50px 80px -20px rgba(0,0,0,.6)">
  <div style="width:100%;height:100%;border-radius:44px;overflow:hidden;background:#fff;position:relative">
    <div style="height:110px;padding:56px 18px 0;display:flex;align-items:center;gap:10px;font:600 14px Inter">
      <img src="{LOGO('badge-black')}" style="width:32px;border-radius:50%">axchannels<span style="margin-left:auto;font-size:20px">···</span></div>
    <img src="{A('social/ax-channels-post-headline-1080.png')}" style="width:332px">
    <div style="padding:14px 18px;font:400 13px/1.5 Inter;color:#111"><b>axchannels</b> Websites and digital products for South African businesses. Rated 5.0 from 16 Google reviews.</div>
  </div>
  <div class="abs" style="left:50%;top:26px;width:110px;height:30px;margin-left:-55px;background:#0b0b0c;border-radius:20px"></div>
</div>""")

    # 12 poster on a wall
    scene("poster", "linear-gradient(180deg, #e6e4df, #d1cec7)", f"""
<img class="abs" src="{A('marketing/poster-a2.png')}" style="left:400px;top:60px;width:400px;filter:drop-shadow(0 22px 26px rgba(0,0,0,.3))">
<div class="abs" style="left:390px;top:50px;width:420px;height:586px;border:10px solid #1a1a1a;box-shadow:inset 0 0 0 1px #000"></div>""")


def main():
    build()
    PAGES.mkdir(parents=True, exist_ok=True)
    jobs = []
    for name, html in SCENES.items():
        f = PAGES / f"mockup-{name}.html"
        f.write_text(html)
        jobs.append({"src": str(f), "out": str(BRAND / f"mockups/ax-channels-mockup-{name}.jpg"), "w": 1200, "h": 800, "scale": 2, "wait": 200})
    jf = BRAND / "build/.jobs-mockups.json"
    jf.write_text(json.dumps(jobs))
    env = {**os.environ, "NODE_PATH": subprocess.check_output(["npm", "root", "-g"], text=True).strip()}
    subprocess.run(["node", str(BRAND / "build/render.js"), str(jf)], check=True, env=env)
    jf.unlink()


if __name__ == "__main__":
    main()
