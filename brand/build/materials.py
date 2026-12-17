#!/usr/bin/env python3
"""AX-Channels® marketing materials: social banners, stationery, print and presentation pieces.

Every piece is an HTML page set in the site's own fonts (Inter, Archivo Expanded) and the brand
tokens (DESIGN.md §2), rendered by brand/build/render.js to PNG (and PDF for print).
Print pieces carry 3 mm bleed on every side; PNG proofs are 300 dpi.

Run from the repository root (after logos.py):  python3 brand/build/materials.py
Writes to brand/social, brand/stationery, brand/marketing and brand/email.
Personal banners (brand/social/personal-*) deliberately carry no AX-Channels branding.
"""
import base64
import io
import json
import os
import subprocess
from pathlib import Path

import qrcode
import qrcode.image.svg

ROOT = Path(__file__).resolve().parents[2]
BRAND = ROOT / "brand"
PAGES = BRAND / "build/.pages"
U = lambda p: (ROOT / p).as_uri()          # file URL for a repo path

# ---------------------------------------------------------------- content
STUDIO = "AX-Channels"
LINE = "Digital design &amp; development studio"
PROMISE = "Digital Experiences. Thoughtfully Designed."
HEADLINE = ("Websites and digital products", "for South African businesses.")
SERVICES = ["Website design &amp; development", "UI/UX &amp; product design", "SaaS &amp; enterprise dashboards",
            "Mobile app design", "Branding &amp; digital identity"]
PROCESS = ["Discover", "Define", "Design", "Build or hand off", "Deliver and support"]
PHONE, WA, EMAIL, WEB = "060 102 0774", "wa.me/27601020774", "hello@axchannels.co.za", "axchannels.co.za"
PLACES = "Johannesburg, Gauteng &amp; Ermelo, Mpumalanga"
RATING = ("5.0", "16 Google reviews")
NAME, ROLE = "Sphamandla Xaba", "Founder &amp; Lead Designer"
P_ROLE = "Product &amp; UX Designer"           # personal banners only

LOGO = lambda n: U(f"brand/logo/svg/ax-channels-{n}.svg")
DOTS = U("assets/img/contact-dots-1600.webp")


def qr_svg(data, fg="#0a0a0a"):
    img = qrcode.make(data, image_factory=qrcode.image.svg.SvgPathImage, border=0, box_size=10)
    buf = io.BytesIO(); img.save(buf)
    svg = buf.getvalue().decode().replace('fill="#000000"', f'fill="{fg}"').replace("<?xml version='1.0' encoding='UTF-8'?>\n", "")
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


# ---------------------------------------------------------------- shared styles
BASE = f"""
@font-face {{ font-family: Inter; src: url({U('assets/fonts/inter-latin.woff2')}) format('woff2'); font-weight: 100 900; }}
@font-face {{ font-family: Archivo; src: url({U('assets/fonts/archivo-latin.woff2')}) format('woff2'); font-weight: 700; font-stretch: 62% 125%; }}
:root {{ --black:#0a0a0a; --ink2:#141416; --paper:#f4f4f3; --paper2:#e4e4e4; --white:#fff; --red:#e0301e; --red-ink:#a3190d;
  --grey:#7c7c81; --grey-p:#55555a; --rule:#2a2a2e; --hair:#d6d6d4; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ font-family: Inter, Helvetica, Arial, sans-serif; -webkit-font-smoothing: antialiased; font-feature-settings: "ss01", "cv11"; }}
.wide {{ font-family: Archivo; font-weight: 700; font-stretch: 122%; text-transform: uppercase; }}
.disp {{ font-weight: 600; text-transform: uppercase; letter-spacing: -0.055em; line-height: .9; }}
.disp i, .red {{ font-style: normal; color: var(--red); }}
.eye {{ font: 600 1em/1.3 Inter; text-transform: uppercase; display: flex; align-items: center; gap: .7em; }}
.eye::before {{ content: ""; width: .62em; height: .62em; border-radius: 50%; background: var(--red); flex: none; }}
.dots {{ position: absolute; background: url({DOTS}) center / contain no-repeat; pointer-events: none;
  -webkit-mask-image: radial-gradient(closest-side, #000 52%, transparent 100%); mask-image: radial-gradient(closest-side, #000 52%, transparent 100%); }}
.on-paper .dots {{ filter: invert(1); }}
img.logo {{ display: block; }}
"""


def page(name, w, h, body, css="", unit="px", cls=""):
    """Write an HTML page of w x h `unit`; returns its path."""
    PAGES.mkdir(parents=True, exist_ok=True)
    f = PAGES / f"{name}.html"
    pg = f"@page {{ size: {w}{unit} {h}{unit}; margin: 0; }}" if unit == "mm" else ""
    f.write_text(f"""<!doctype html><html><head><meta charset="utf-8"><style>{BASE}{pg}
html, body {{ width: {w}{unit}; height: {h}{unit}; overflow: hidden; }}
body {{ position: relative; }}
{css}</style></head><body class="{cls}">{body}</body></html>""")
    return f


JOBS = []
MM = 96 / 25.4            # CSS px per mm
DPI300 = 300 / 96


def png(src, out, w, h, scale=1, unit="px", **kw):
    if unit == "mm":
        w, h, scale = w * MM, h * MM, DPI300
    JOBS.append({"src": str(src), "out": str(BRAND / out), "w": w, "h": h, "scale": scale, **kw})


def pdf(src, out, w, h, unit="mm"):
    JOBS.append({"src": str(src), "out": str(BRAND / out), "w": w * (MM if unit == "mm" else 1), "h": h * (MM if unit == "mm" else 1), "pdf": {}})


# ================================================================ SOCIAL: company
def social_company():
    # LinkedIn company page cover, 1128 x 191 (logo overlaps the left; keep the right two-thirds)
    f = page("linkedin-company-banner", 1128, 191, f"""
<div class="dots" style="width:520px;height:520px;right:-120px;top:-160px;opacity:.55"></div>
<div style="position:absolute;left:300px;top:44px">
  <p class="eye" style="color:#fff;font-size:11px;margin-bottom:12px">({LINE})</p>
  <h1 class="disp" style="color:#fff;font-size:35px">{HEADLINE[0]}<br><i>{HEADLINE[1]}</i></h1>
</div>
<p class="wide" style="position:absolute;right:28px;bottom:22px;color:#fff;font-size:10px;letter-spacing:.06em">{WEB}</p>
""", "body{background:var(--black);overflow:hidden}")
    png(f, "social/ax-channels-linkedin-company-banner-1128x191.png", 1128, 191)
    png(f, "social/ax-channels-linkedin-company-banner-2256x382.png", 1128, 191, scale=2)

    # Facebook page cover, 1640 x 624 (mobile shows the centre ~1100 px; keep everything inside it)
    f = page("facebook-page-cover", 1640, 624, f"""
<div class="dots" style="width:1100px;height:1100px;right:-180px;top:-240px;opacity:.6"></div>
<div style="position:absolute;left:270px;top:150px;width:900px">
  <p class="eye" style="color:#fff;font-size:20px;margin-bottom:26px">({LINE}, South Africa)</p>
  <h1 class="disp" style="color:#fff;font-size:82px">{HEADLINE[0]}<br><i>{HEADLINE[1]}</i></h1>
  <div style="display:flex;gap:40px;align-items:center;margin-top:40px;color:#bdbdc0;font-size:20px">
    <span style="color:#fff;font-weight:600"><span class="red" style="font-size:28px;letter-spacing:-.04em">{RATING[0]}</span>&nbsp; ★★★★★ {RATING[1]}</span>
    <span>{WEB}</span><span>WhatsApp {PHONE}</span>
  </div>
</div>
""", "body{background:var(--black)}")
    png(f, "social/ax-channels-facebook-page-cover-1640x624.png", 1640, 624)

    # X / Twitter header 1500 x 500
    f = page("x-header", 1500, 500, f"""
<div class="dots" style="width:900px;height:900px;right:-160px;top:-200px;opacity:.6"></div>
<div style="position:absolute;left:96px;top:120px">
  <p class="eye" style="color:#fff;font-size:18px;margin-bottom:22px">({PROMISE})</p>
  <h1 class="disp" style="color:#fff;font-size:72px">{HEADLINE[0]}<br><i>{HEADLINE[1]}</i></h1>
</div>
""", "body{background:var(--black)}")
    png(f, "social/ax-channels-x-header-1500x500.png", 1500, 500)

    # profile pictures (square; LinkedIn and Facebook crop to a circle, so the mark sits well inside)
    for c, bg in (("black", "#0a0a0a"), ("red", "#e0301e"), ("paper", "#f4f4f3")):
        f = page(f"avatar-{c}", 800, 800, f"""<img class="logo" src="{LOGO('monogram-' + ('white' if c == 'black' else 'mono-white' if c == 'red' else 'black'))}"
          style="position:absolute;left:50%;top:50%;width:470px;transform:translate(-50%,-46%)">""", f"body{{background:{bg}}}")
        png(f, f"social/ax-channels-profile-picture-{c}-800.png", 800, 800)

    # Instagram / LinkedIn posts 1080 x 1080 and a story 1080 x 1920
    posts = {
        "post-headline": (f"""<div class="dots" style="width:1100px;height:1100px;right:-360px;top:-200px;opacity:.6"></div>
<p class="eye" style="position:absolute;left:80px;top:90px;color:#fff;font-size:24px">({LINE})</p>
<h1 class="disp" style="position:absolute;left:76px;bottom:200px;color:#fff;font-size:118px;width:920px">{HEADLINE[0]} <i>{HEADLINE[1]}</i></h1>
<img class="logo" src="{LOGO('wordmark-white')}" style="position:absolute;left:80px;bottom:84px;height:30px">
<p style="position:absolute;right:80px;bottom:84px;color:#bdbdc0;font-size:24px">{WEB}</p>""", "var(--black)", ""),
        "post-services": (f"""<p class="eye" style="position:absolute;left:80px;top:90px;font-size:24px">(What we do)</p>
<ol style="position:absolute;left:80px;right:80px;top:200px;list-style:none;border-top:2px solid var(--black)">
{''.join(f'<li style="display:flex;justify-content:space-between;align-items:baseline;padding:30px 0;border-bottom:1px solid var(--hair)"><span class="disp" style="font-size:52px;letter-spacing:-.045em">{s}</span><span style="font:500 22px Inter;color:var(--grey-p)">0{i + 1}</span></li>' for i, s in enumerate(SERVICES))}
</ol>
<img class="logo" src="{LOGO('wordmark-black')}" style="position:absolute;left:80px;bottom:84px;height:30px">
<p style="position:absolute;right:80px;bottom:84px;color:var(--grey-p);font-size:24px">{WEB}</p>""", "var(--paper)", "on-paper"),
        "post-reviews": (f"""<div class="dots" style="width:900px;height:900px;left:-200px;bottom:-260px;opacity:.5"></div>
<p class="eye" style="position:absolute;left:80px;top:90px;color:#fff;font-size:24px">(Client reviews)</p>
<p class="red" style="position:absolute;left:72px;top:190px;font:600 380px/.85 Inter;letter-spacing:-.06em">{RATING[0]}</p>
<p style="position:absolute;left:80px;top:540px;color:var(--red);font-size:52px;letter-spacing:.12em">★★★★★</p>
<p class="disp" style="position:absolute;left:80px;top:640px;color:#fff;font-size:66px;width:900px">Rated 5.0 out of 5 from <i>16 Google reviews.</i></p>
<img class="logo" src="{LOGO('wordmark-white')}" style="position:absolute;left:80px;bottom:84px;height:30px">
<p style="position:absolute;right:80px;bottom:84px;color:#bdbdc0;font-size:24px">{WEB}</p>""", "var(--black)", ""),
    }
    for name, (body, bg, cls) in posts.items():
        f = page(name, 1080, 1080, body, f"body{{background:{bg}}}", cls=cls)
        png(f, f"social/ax-channels-{name}-1080.png", 1080, 1080)
    f = page("story", 1080, 1920, f"""
<div class="dots" style="width:1500px;height:1500px;left:-210px;top:120px;opacity:.6"></div>
<img class="logo" src="{LOGO('wordmark-white')}" style="position:absolute;left:80px;top:150px;height:34px">
<h1 class="disp" style="position:absolute;left:76px;top:1060px;color:#fff;font-size:116px;width:940px">Have a project in mind? <i>Let's talk.</i></h1>
<div style="position:absolute;left:80px;right:80px;bottom:240px;display:flex;justify-content:space-between;align-items:center;background:var(--red);color:#fff;border-radius:10px;padding:34px 40px;font:600 34px Inter">WhatsApp {PHONE}<span>↗</span></div>
<p style="position:absolute;left:80px;bottom:160px;color:#bdbdc0;font-size:28px">{WEB} &nbsp;·&nbsp; {EMAIL}</p>
""", "body{background:var(--black)}")
    png(f, "social/ax-channels-story-1080x1920.png", 1080, 1920)


# ================================================================ SOCIAL: personal (no AX-Channels)
def social_personal():
    # A designer's canvas: a fine dot grid, the name inside a selection frame with handles,
    # and a red multiplayer cursor carrying the role. No studio name, mark or colours beyond red.
    def banner(w, h, left, top, size, sub):
        return page(f"personal-{w}x{h}", w, h, f"""
<div class="grid"></div>
<div class="frame" style="left:{left}px;top:{top}px">
  <span class="tag">Frame</span>
  <h1 class="disp" style="font-size:{size}px;color:#fff">{NAME.split()[0]}<br>{NAME.split()[1]}</h1>
  <i class="h tl"></i><i class="h tr"></i><i class="h bl"></i><i class="h br"></i>
  <div class="cursor">
    <svg width="{size * .34}" height="{size * .34}" viewBox="0 0 26 26"><path d="M4 2 L4 21 L9 16.5 L12.6 24 L16 22.4 L12.5 15 L19 15 Z" fill="#e0301e" stroke="#fff" stroke-width="1.4" stroke-linejoin="round"/></svg>
    <span class="label" style="font-size:{size * .2}px">{P_ROLE}</span>
  </div>
  <p class="sub" style="font-size:{size * .17}px">{sub}</p>
</div>
""", f"""body {{ background: #0b0b0c; }}
.grid {{ position:absolute; inset:0; background-image: radial-gradient(circle, rgba(255,255,255,.16) 1.1px, transparent 1.4px); background-size: 24px 24px;
  -webkit-mask-image: linear-gradient(90deg, transparent 0%, #000 30%, #000 100%); mask-image: linear-gradient(90deg, transparent 0%, #000 30%, #000 100%); }}
.frame {{ position:absolute; padding: {size * .18}px {size * .26}px {size * .2}px; border: 2px solid #e0301e; }}
.frame .tag {{ position:absolute; left:-1px; top:-{size * .32}px; font: 500 {size * .15}px Inter; color:#e0301e; }}
.frame .h {{ position:absolute; width:{size * .11}px; height:{size * .11}px; background:#fff; border:1.5px solid #e0301e; }}
.tl {{ left:-{size * .055}px; top:-{size * .055}px }} .tr {{ right:-{size * .055}px; top:-{size * .055}px }}
.bl {{ left:-{size * .055}px; bottom:-{size * .055}px }} .br {{ right:-{size * .055}px; bottom:-{size * .055}px }}
.cursor {{ position:absolute; left:calc(100% - {size * .9}px); top:calc(100% - {size * .2}px); display:flex; align-items:flex-start; gap:2px; }}
.cursor .label {{ margin-top: {size * .22}px; background:#e0301e; color:#fff; font-weight:600; padding:.3em .65em; border-radius: 2px 8px 8px 8px; white-space:nowrap; }}
.sub {{ position:absolute; left:-2px; top:calc(100% + {size * .62}px); color:#9a9aa0; letter-spacing:.01em; white-space:nowrap; }}""")

    sub = "UX research &nbsp;/&nbsp; Interface design &nbsp;/&nbsp; Design systems &nbsp;/&nbsp; Prototyping"
    # LinkedIn personal 1584 x 396: the photo covers the lower left (~0-460 px); keep to the right
    f = banner(1584, 396, 560, 70, 78, sub)
    png(f, "social/personal-linkedin-banner-1584x396.png", 1584, 396)
    png(f, "social/personal-linkedin-banner-3168x792.png", 1584, 396, scale=2)
    # Facebook personal cover 1640 x 624: the photo sits bottom-left on desktop; mobile crops to the centre
    f = banner(1640, 624, 480, 150, 112, sub)
    png(f, "social/personal-facebook-cover-1640x624.png", 1640, 624)


# ================================================================ STATIONERY
def contacts_html(color="var(--black)", sub="var(--grey-p)", size=8.2, gap=1.6, name=True):
    rows = ([f'<p style="font:600 {size * 1.25}pt/1.2 Inter;color:{color}">{NAME}</p><p style="font:400 {size}pt/1.3 Inter;color:{sub};margin-bottom:{gap * 1.6}mm">{ROLE}</p>'] if name else [])
    rows += [f'<p style="font:400 {size}pt/1.5 Inter;color:{color}">{v}</p>'
             for v in (f'{PHONE} <span style="color:{sub}">call or WhatsApp</span>', EMAIL, WEB)]
    return "".join(rows)


def stationery():
    B = 3  # bleed, mm
    # business cards 85 x 55 mm + bleed
    W, H = 85 + 2 * B, 55 + 2 * B
    front = page("card-front", W, H, f"""
<div class="dots" style="width:70mm;height:70mm;right:-14mm;top:-10mm;opacity:.6"></div>
<img class="logo" src="{LOGO('wordmark-white')}" style="position:absolute;left:{B + 7}mm;bottom:{B + 14}mm;width:52mm">
<p class="eye" style="position:absolute;left:{B + 7}mm;bottom:{B + 7}mm;color:#bdbdc0;font-size:6.2pt">{LINE}</p>
""", "body{background:var(--black)}", unit="mm")
    back = page("card-back", W, H, f"""
<div style="position:absolute;left:{B + 7}mm;top:{B + 7}mm">{contacts_html(size=7.2)}</div>
<img class="logo" src="{LOGO('monogram-black')}" style="position:absolute;right:{B + 7}mm;top:{B + 7.4}mm;width:11mm">
<p style="position:absolute;left:{B + 7}mm;bottom:{B + 6}mm;font:500 6pt Inter;color:var(--grey-p)">{PLACES.replace(' &amp; ', ' · ')}</p>
<img src="{qr_svg('https://axchannels.co.za')}" style="position:absolute;right:{B + 7}mm;bottom:{B + 6}mm;width:13mm">
<i style="position:absolute;left:0;right:0;top:0;height:{B + 1.6}mm;background:var(--red)"></i>
""", "body{background:#fff}", unit="mm")
    for side, f in (("front", front), ("back", back)):
        png(f, f"stationery/business-card-{side}-85x55mm-bleed.png", W, H, unit="mm")
        pdf(f, f"stationery/business-card-{side}-85x55mm-bleed.pdf", W, H)

    # letterhead A4 (no bleed: office printers); an editable HTML copy sits beside the PDF
    letter_body = f"""
<header style="position:absolute;left:20mm;right:20mm;top:18mm;display:flex;justify-content:space-between;align-items:flex-start">
  <img class="logo" src="{{wm}}" style="width:62mm">
  <div style="text-align:right;font:400 7.6pt/1.5 Inter;color:var(--grey-p)">{PHONE}<br>{EMAIL}<br>{WEB}</div>
</header>
<i style="position:absolute;left:20mm;top:33mm;width:12mm;height:1mm;background:var(--red)"></i>
<main contenteditable="true" style="position:absolute;left:20mm;right:20mm;top:52mm;bottom:40mm;font:400 10pt/1.6 Inter;color:var(--black);outline:none">
  <p style="color:var(--grey-p);margin-bottom:8mm">7 December 2026</p>
  <p style="margin-bottom:6mm">Dear [Name],</p>
  <p style="margin-bottom:4mm">[Your letter starts here. Click to edit, then print to PDF on A4 with margins set to none.]</p>
  <p style="margin-bottom:4mm">Thank you for considering AX-Channels. We design and develop websites, and design mobile apps, dashboards and software interfaces for South African businesses. Every project starts with understanding your business, and the scope and cost are agreed before work begins.</p>
  <p style="margin:10mm 0 1mm">Kind regards,</p>
  <p style="font-weight:600;margin-top:12mm">{NAME}</p><p style="color:var(--grey-p)">{ROLE}</p>
</main>
<footer style="position:absolute;left:20mm;right:20mm;bottom:14mm;border-top:.3mm solid var(--black);padding-top:3mm;display:flex;justify-content:space-between;font:400 7pt/1.4 Inter;color:var(--grey-p)">
  <span><b style="color:var(--black);font-weight:600">AX-Channels®</b> &nbsp;{LINE}</span><span>{PLACES}</span>
</footer>"""
    f = page("letterhead-a4", 210, 297, letter_body.replace("{wm}", LOGO("wordmark-black")), "body{background:#fff}", unit="mm")
    pdf(f, "stationery/letterhead-a4.pdf", 210, 297)
    png(f, "stationery/letterhead-a4.png", 210, 297, unit="mm")
    # portable editable template: logo relative to brand/stationery/
    (BRAND / "stationery").mkdir(parents=True, exist_ok=True)
    tpl = f.read_text().replace(LOGO("wordmark-black"), "../logo/svg/ax-channels-wordmark-black.svg") \
        .replace(U("assets/fonts/inter-latin.woff2"), "../../assets/fonts/inter-latin.woff2") \
        .replace(U("assets/fonts/archivo-latin.woff2"), "../../assets/fonts/archivo-latin.woff2").replace(DOTS, "../../assets/img/contact-dots-1600.webp")
    (BRAND / "stationery/letterhead-a4-editable.html").write_text(tpl.replace("<title>", "<title>").replace("<head>", "<head><title>AX-Channels letterhead</title>"))

    # compliments slip DL 210 x 99 mm
    f = page("compliments-dl", 210, 99, f"""
<img class="logo" src="{LOGO('wordmark-black')}" style="position:absolute;left:14mm;top:14mm;width:56mm">
<p class="disp" style="position:absolute;left:14mm;bottom:16mm;font-size:30pt">With <i>compliments.</i></p>
<div style="position:absolute;right:14mm;bottom:16mm;text-align:right">{contacts_html(size=7.6, name=False)}</div>
<div class="dots" style="width:90mm;height:90mm;right:-24mm;top:-40mm;opacity:.35"></div>
""", "body{background:#fff}", unit="mm", cls="on-paper")
    pdf(f, "stationery/compliments-slip-dl.pdf", 210, 99)
    png(f, "stationery/compliments-slip-dl.png", 210, 99, unit="mm")

    # DL envelope 220 x 110 mm (front)
    f = page("envelope-dl", 220, 110, f"""
<img class="logo" src="{LOGO('wordmark-black')}" style="position:absolute;left:12mm;top:12mm;width:46mm">
<p style="position:absolute;left:12mm;top:21mm;font:400 6.8pt/1.45 Inter;color:var(--grey-p)">{LINE}<br>{PLACES}<br>{WEB}</p>
<i style="position:absolute;left:0;bottom:0;width:100%;height:3mm;background:var(--red)"></i>
<div style="position:absolute;left:110mm;top:56mm;font:400 9pt/1.7 Inter;color:#b0b0b3">[Recipient name]<br>[Company]<br>[Street address]<br>[City, postal code]</div>
""", "body{background:#fff}", unit="mm")
    pdf(f, "stationery/envelope-dl.pdf", 220, 110)
    png(f, "stationery/envelope-dl.png", 220, 110, unit="mm")

    # invoice A4
    rows = [("Business Website", "Up to 5 pages, responsive design and development, WhatsApp integration", "1", "R5,999.00")]
    f = page("invoice-a4", 210, 297, f"""
<header style="position:absolute;left:20mm;right:20mm;top:18mm;display:flex;justify-content:space-between">
  <img class="logo" src="{LOGO('wordmark-black')}" style="width:58mm;height:fit-content">
  <div style="text-align:right"><p class="disp" style="font-size:30pt">Invoice<span class="red">.</span></p>
  <p style="font:400 8pt/1.6 Inter;color:var(--grey-p);margin-top:3mm">No. INV-0001<br>Date 7 December 2026<br>Due 21 December 2026</p></div>
</header>
<section style="position:absolute;left:20mm;right:20mm;top:62mm;display:grid;grid-template-columns:1fr 1fr;gap:10mm;font:400 8.6pt/1.6 Inter">
  <div><p class="eye" style="font-size:7pt;margin-bottom:2mm">From</p><b style="font-weight:600">AX-Channels</b><br>{PLACES}<br>{PHONE} · {EMAIL}</div>
  <div><p class="eye" style="font-size:7pt;margin-bottom:2mm">Bill to</p><b style="font-weight:600">[Client company]</b><br>[Contact person]<br>[Address]<br>[Email]</div>
</section>
<table style="position:absolute;left:20mm;right:20mm;top:105mm;width:170mm;border-collapse:collapse;font:400 8.6pt/1.5 Inter">
  <thead><tr style="border-top:.4mm solid var(--black);border-bottom:.2mm solid var(--hair);text-align:left;font-weight:600;text-transform:uppercase;font-size:7pt">
    <th style="padding:3mm 0">Item</th><th>Description</th><th style="text-align:right">Qty</th><th style="text-align:right">Amount</th></tr></thead>
  <tbody>{''.join(f'<tr style="border-bottom:.2mm solid var(--hair)"><td style="padding:4mm 0;font-weight:600;width:42mm">{a}</td><td style="color:var(--grey-p);padding-right:6mm">{b}</td><td style="text-align:right">{c}</td><td style="text-align:right;width:28mm">{d}</td></tr>' for a, b, c, d in rows)}
  <tr><td></td><td style="padding:3mm 0;text-align:right;color:var(--grey-p)" colspan="2">Subtotal</td><td style="text-align:right">R5,999.00</td></tr>
  <tr style="border-top:.4mm solid var(--black)"><td></td><td colspan="2" style="padding:4mm 0;text-align:right;font-weight:600;text-transform:uppercase">Total due</td><td style="text-align:right;font:600 13pt Inter;color:var(--red)">R5,999.00</td></tr></tbody>
</table>
<section style="position:absolute;left:20mm;right:20mm;bottom:34mm;display:grid;grid-template-columns:1fr 1fr;gap:10mm;font:400 8pt/1.6 Inter;color:var(--grey-p)">
  <div><p class="eye" style="font-size:7pt;margin-bottom:2mm;color:var(--black)">Payment details</p>Bank: [Bank]<br>Account name: AX-Channels<br>Account no.: [Number] · Branch: [Code]<br>Reference: INV-0001</div>
  <div><p class="eye" style="font-size:7pt;margin-bottom:2mm;color:var(--black)">Notes</p>Thank you for your business. Questions about this invoice: {EMAIL}.</div>
</section>
<footer style="position:absolute;left:20mm;right:20mm;bottom:14mm;border-top:.3mm solid var(--black);padding-top:3mm;display:flex;justify-content:space-between;font:400 7pt Inter;color:var(--grey-p)">
  <span><b style="color:var(--black);font-weight:600">AX-Channels®</b> &nbsp;{LINE}</span><span>{WEB}</span></footer>
""", "body{background:#fff}", unit="mm")
    pdf(f, "stationery/invoice-template-a4.pdf", 210, 297)
    png(f, "stationery/invoice-template-a4.png", 210, 297, unit="mm")

    # proposal cover A4
    f = page("proposal-cover-a4", 210, 297, f"""
<div class="dots" style="width:230mm;height:230mm;right:-70mm;top:30mm;opacity:.65"></div>
<img class="logo" src="{LOGO('wordmark-white')}" style="position:absolute;left:18mm;top:18mm;width:58mm">
<p class="eye" style="position:absolute;left:18mm;top:150mm;color:#fff;font-size:9pt">(Proposal · December 2026)</p>
<h1 class="disp" style="position:absolute;left:17mm;top:162mm;color:#fff;font-size:44pt;width:170mm">Website design &amp; development <i>for [Client name].</i></h1>
<div style="position:absolute;left:18mm;right:18mm;bottom:18mm;border-top:.3mm solid #3a3a3e;padding-top:4mm;display:flex;justify-content:space-between;font:400 8pt/1.5 Inter;color:#bdbdc0">
  <span>Prepared by {NAME}, {ROLE}</span><span>{WEB}</span></div>
""", "body{background:var(--black)}", unit="mm")
    pdf(f, "stationery/proposal-cover-a4.pdf", 210, 297)
    png(f, "stationery/proposal-cover-a4.png", 210, 297, unit="mm")


# ================================================================ EMAIL SIGNATURE
def email_signature():
    """Table-based HTML that survives Gmail, Outlook and Apple Mail. Images are hosted on the site."""
    host = "https://axchannels.co.za/brand/email"
    (BRAND / "email").mkdir(parents=True, exist_ok=True)
    sig = f"""<table cellpadding="0" cellspacing="0" border="0" role="presentation" style="font-family:Arial,Helvetica,sans-serif;color:#0a0a0a;border-collapse:collapse">
  <tr>
    <td style="padding:0 18px 0 0;vertical-align:top;border-right:2px solid #e0301e">
      <img src="{host}/ax-channels-email-badge.png" width="64" height="64" alt="AX-Channels" style="display:block;border:0;border-radius:12px">
    </td>
    <td style="padding:0 0 0 18px;vertical-align:top">
      <p style="margin:0;font-size:15px;line-height:20px;font-weight:bold;color:#0a0a0a">{NAME}</p>
      <p style="margin:0 0 8px;font-size:13px;line-height:18px;color:#55555a">{ROLE}, AX-Channels</p>
      <p style="margin:0;font-size:13px;line-height:19px;color:#0a0a0a">
        <a href="https://wa.me/27601020774" style="color:#0a0a0a;text-decoration:none">{PHONE}</a> &nbsp;<span style="color:#b0b0b3">|</span>&nbsp;
        <a href="mailto:{EMAIL}" style="color:#0a0a0a;text-decoration:none">{EMAIL}</a></p>
      <p style="margin:0 0 10px;font-size:13px;line-height:19px"><a href="https://{WEB}" style="color:#e0301e;text-decoration:none;font-weight:bold">{WEB}</a>
        <span style="color:#55555a"> &nbsp;·&nbsp; {PLACES}</span></p>
      <img src="{host}/ax-channels-email-wordmark.png" width="150" height="17" alt="AX-Channels®" style="display:block;border:0">
    </td>
  </tr>
</table>
"""
    (BRAND / "email/email-signature.html").write_text(f"""<!doctype html><html><head><meta charset="utf-8"><title>AX-Channels email signature</title></head>
<body style="margin:24px">
<!-- Copy everything between the markers into your mail client's signature editor (open this file in a browser, select, copy). -->
<!-- SIGNATURE START -->
{sig}<!-- SIGNATURE END -->
</body></html>""")
    # hosted images (2x for crisp display)
    JOBS.append({"src": str(BRAND / "logo/svg/ax-channels-badge-black.svg"), "out": str(BRAND / "email/ax-channels-email-badge.png"), "w": 128, "h": 128, "transparent": True})
    wm = BRAND / "logo/svg/ax-channels-wordmark-black.svg"
    JOBS.append({"src": str(wm), "out": str(BRAND / "email/ax-channels-email-wordmark.png"), "w": 300, "h": 34, "transparent": True})
    # preview: the signature in a mail-like frame, with the images taken from the local files
    prev = sig.replace(f"{host}/ax-channels-email-badge.png", LOGO("badge-black")).replace(f"{host}/ax-channels-email-wordmark.png", LOGO("wordmark-black"))
    f = page("email-signature-preview", 760, 260, f"""<div style="margin:28px 32px;font:400 14px/1.6 Arial;color:#333">
<p style="margin-bottom:14px">Kind regards,</p>{prev}</div>""", "body{background:#fff}")
    png(f, "email/email-signature-preview.png", 760, 260, scale=2)


# ================================================================ MARKETING / PRINT
def marketing():
    B = 3
    # A5 flyer, double-sided
    W, H = 148 + 2 * B, 210 + 2 * B
    front = page("flyer-a5-front", W, H, f"""
<div class="dots" style="width:170mm;height:170mm;right:-50mm;top:10mm;opacity:.65"></div>
<img class="logo" src="{LOGO('wordmark-white')}" style="position:absolute;left:{B + 12}mm;top:{B + 12}mm;width:52mm">
<p class="eye" style="position:absolute;left:{B + 12}mm;top:{B + 104}mm;color:#fff;font-size:7.5pt">({LINE})</p>
<h1 class="disp" style="position:absolute;left:{B + 11.5}mm;top:{B + 112}mm;color:#fff;font-size:34pt;width:124mm">{HEADLINE[0]} <i>{HEADLINE[1]}</i></h1>
<div style="position:absolute;left:{B + 12}mm;right:{B + 12}mm;bottom:{B + 12}mm;display:flex;justify-content:space-between;align-items:flex-end;color:#bdbdc0;font:400 7.5pt/1.5 Inter">
  <span><span class="red" style="font:600 20pt Inter;letter-spacing:-.04em">{RATING[0]}</span><br>★★★★★ {RATING[1]}</span>
  <span style="text-align:right">{WEB}<br>WhatsApp {PHONE}</span></div>
""", "body{background:var(--black)}", unit="mm")
    back = page("flyer-a5-back", W, H, f"""
<p class="eye" style="position:absolute;left:{B + 12}mm;top:{B + 12}mm;font-size:7.5pt">(What we do)</p>
<ol style="position:absolute;left:{B + 12}mm;right:{B + 12}mm;top:{B + 22}mm;list-style:none;border-top:.5mm solid var(--black)">
{''.join(f'<li style="display:flex;justify-content:space-between;align-items:baseline;padding:3.6mm 0;border-bottom:.2mm solid var(--hair)"><span class="disp" style="font-size:14pt;letter-spacing:-.04em">{s}</span><span style="font:500 7pt Inter;color:var(--grey-p)">0{i + 1}</span></li>' for i, s in enumerate(SERVICES))}
</ol>
<p class="eye" style="position:absolute;left:{B + 12}mm;top:{B + 104}mm;font-size:7.5pt">(How we work)</p>
<ol style="position:absolute;left:{B + 12}mm;right:{B + 12}mm;top:{B + 113}mm;list-style:none;display:grid;grid-template-columns:repeat(5,1fr);gap:2mm;border-top:.5mm solid var(--red)">
{''.join(f'<li style="padding-top:2.6mm;font:500 7pt/1.25 Inter"><span style="display:block;font:600 15pt Inter;letter-spacing:-.05em;margin-bottom:1.5mm">0{i + 1}</span>{s}</li>' for i, s in enumerate(PROCESS))}
</ol>
<p style="position:absolute;left:{B + 12}mm;right:{B + 46}mm;top:{B + 140}mm;font:400 8.5pt/1.5 Inter;color:var(--grey-p)">Every project starts with understanding your business, and the scope and cost are agreed before work begins. Websites from <b style="color:var(--black)">R2,999</b>.</p>
<div style="position:absolute;left:{B + 12}mm;right:{B + 44}mm;bottom:{B + 12}mm">
  <p class="disp" style="font-size:18pt;margin-bottom:4mm">Have a project in mind? <i>Let's talk.</i></p>{contacts_html(size=7.6, name=False)}</div>
<img src="{qr_svg('https://wa.me/27601020774')}" style="position:absolute;right:{B + 12}mm;bottom:{B + 13}mm;width:24mm">
<p style="position:absolute;right:{B + 12}mm;bottom:{B + 8}mm;font:600 6pt Inter;text-transform:uppercase;width:24mm;text-align:center">Scan to WhatsApp</p>
""", "body{background:#fff}", unit="mm")
    for side, f in (("front", front), ("back", back)):
        pdf(f, f"marketing/flyer-a5-{side}-bleed.pdf", W, H)
        png(f, f"marketing/flyer-a5-{side}-bleed.png", W, H, unit="mm")

    # A2 poster (420 x 594 mm) — rendered at 1/4 scale in CSS, so the PNG is print resolution at 150 dpi
    f = page("poster-a2", 420, 594, f"""
<div class="dots" style="width:520mm;height:520mm;right:-160mm;top:-40mm;opacity:.65"></div>
<img class="logo" src="{LOGO('wordmark-white')}" style="position:absolute;left:28mm;top:28mm;width:130mm">
<p class="eye" style="position:absolute;left:28mm;top:330mm;color:#fff;font-size:20pt">({PROMISE})</p>
<h1 class="disp" style="position:absolute;left:26mm;top:356mm;color:#fff;font-size:100pt;width:370mm">{HEADLINE[0]} <i>{HEADLINE[1]}</i></h1>
<div style="position:absolute;left:28mm;right:28mm;bottom:28mm;border-top:.6mm solid #3a3a3e;padding-top:8mm;display:flex;justify-content:space-between;align-items:center;color:#bdbdc0;font:400 18pt Inter">
  <span>{WEB}</span><span>WhatsApp {PHONE}</span><img src="{qr_svg('https://axchannels.co.za', '#ffffff')}" style="width:40mm"></div>
""", "body{background:var(--black)}", unit="mm")
    pdf(f, "marketing/poster-a2.pdf", 420, 594)
    JOBS.append({"src": str(f), "out": str(BRAND / "marketing/poster-a2.png"), "w": 420 * MM, "h": 594 * MM, "scale": 150 / 96})

    # roll-up banner 850 x 2000 mm (the "board"): artwork + 100 mm base allowance at the bottom
    f = page("rollup-850x2000", 850, 2000, f"""
<div class="dots" style="width:1400mm;height:1400mm;left:-280mm;top:420mm;opacity:.6"></div>
<img class="logo" src="{LOGO('wordmark-white')}" style="position:absolute;left:70mm;top:110mm;width:560mm">
<p class="eye" style="position:absolute;left:70mm;top:220mm;color:#bdbdc0;font-size:64pt">{LINE}</p>
<h1 class="disp" style="position:absolute;left:66mm;top:1060mm;color:#fff;font-size:200pt;width:740mm">Thoughtfully <i>designed.</i></h1>
<ul style="position:absolute;left:70mm;top:1420mm;list-style:none;color:#fff;font:500 80pt/1.6 Inter">{''.join(f'<li>{s}</li>' for s in SERVICES)}</ul>
<div style="position:absolute;left:0;right:0;bottom:100mm;height:150mm;background:var(--red);display:flex;align-items:center;justify-content:space-between;padding:0 70mm;color:#fff;font:600 110pt Inter">
  <span>{WEB}</span><span>{PHONE}</span></div>
""", "body{background:var(--black)}", unit="mm")
    pdf(f, "marketing/rollup-banner-850x2000mm.pdf", 850, 2000)
    JOBS.append({"src": str(f), "out": str(BRAND / "marketing/rollup-banner-850x2000mm.png"), "w": 850 * MM, "h": 2000 * MM, "scale": 0.4})

    # billboard (2:1, 48-sheet proportion) 4000 x 2000 px
    f = page("billboard", 2000, 1000, f"""
<div class="dots" style="width:1300px;height:1300px;right:-180px;top:-150px;opacity:.65"></div>
<h1 class="disp" style="position:absolute;left:90px;top:150px;color:#fff;font-size:150px;width:1300px">Your business, <i>beautifully online.</i></h1>
<img class="logo" src="{LOGO('wordmark-white')}" style="position:absolute;left:94px;bottom:96px;height:52px">
<p style="position:absolute;right:96px;bottom:92px;color:#fff;font:600 44px Inter"><span class="red">{WEB}</span> &nbsp; {PHONE}</p>
""", "body{background:var(--black)}")
    png(f, "marketing/billboard-2to1-4000x2000.png", 2000, 1000, scale=2)

    # presentation slides 1920 x 1080 and a video-call background
    slides = {
        "slide-title": (f"""<div class="dots" style="width:1300px;height:1300px;right:-260px;top:-140px;opacity:.6"></div>
<img class="logo" src="{LOGO('wordmark-white')}" style="position:absolute;left:120px;top:110px;height:36px">
<p class="eye" style="position:absolute;left:120px;top:560px;color:#fff;font-size:26px">(Proposal · December 2026)</p>
<h1 class="disp" style="position:absolute;left:116px;top:620px;color:#fff;font-size:120px;width:1500px">Website design <i>for [Client name].</i></h1>
<p style="position:absolute;left:120px;bottom:100px;color:#bdbdc0;font-size:24px">{NAME}, {ROLE}</p>""", "var(--black)", ""),
        "slide-content": (f"""<p class="eye" style="position:absolute;left:120px;top:110px;font-size:24px">(How we work)</p>
<h2 class="disp" style="position:absolute;left:116px;top:170px;font-size:96px">Five steps, <i>no surprises.</i></h2>
<ol style="position:absolute;left:120px;right:120px;top:480px;list-style:none;display:grid;grid-template-columns:repeat(5,1fr);border-top:3px solid var(--black)">
{''.join(f'<li style="padding:30px 28px 0 0;border-right:1px solid var(--hair);margin-right:28px"><span style="display:block;font:500 80px/1 Inter;letter-spacing:-.07em;margin-bottom:34px">0{i + 1}</span><b style="font:600 28px Inter;letter-spacing:-.03em">{s}</b></li>' for i, s in enumerate(PROCESS))}
</ol>
<img class="logo" src="{LOGO('wordmark-black')}" style="position:absolute;left:120px;bottom:90px;height:24px">
<p style="position:absolute;right:120px;bottom:88px;color:var(--grey-p);font-size:22px">02</p>""", "var(--paper)", "on-paper"),
        "video-call-background": (f"""<div class="dots" style="width:1400px;height:1400px;right:-420px;top:-200px;opacity:.5"></div>
<img class="logo" src="{LOGO('wordmark-white')}" style="position:absolute;right:110px;top:90px;height:30px">
<p style="position:absolute;right:110px;bottom:80px;color:#9a9aa0;font-size:22px">{WEB}</p>""", "#101012", ""),
    }
    for name, (body, bg, cls) in slides.items():
        f = page(name, 1920, 1080, body, f"body{{background:{bg}}}", cls=cls)
        png(f, f"marketing/{name}-1920x1080.png", 1920, 1080)


def main():
    social_company(); social_personal(); stationery(); email_signature(); marketing()
    jf = BRAND / "build/.jobs-materials.json"
    jf.write_text(json.dumps(JOBS))
    env = {**os.environ, "NODE_PATH": subprocess.check_output(["npm", "root", "-g"], text=True).strip()}
    subprocess.run(["node", str(BRAND / "build/render.js"), str(jf)], check=True, env=env)
    jf.unlink()


if __name__ == "__main__":
    main()
