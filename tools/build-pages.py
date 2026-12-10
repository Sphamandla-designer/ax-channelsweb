"""Build the AX-Channels pages.

The site stays static: this script writes plain HTML files that are
committed, so nothing needs to run to serve the site. Edit the copy or the
shared parts (tabs, contact, footer) here, then run from the repository root:

    python3 tools/build-pages.py

Service pages are defined in tools/service_pages.py.
"""
import json
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
V = "20261231"
SITE = "https://axchannels.co.za"  # production origin for canonical URLs, sitemap and structured data
PHONE_CALL = "+27601020774"
PHONE_WA = PHONE_CALL  # one number for WhatsApp and calls
WA_BASE = "https://wa.me/27601020774"
PHONE_TEXT = "060 102 0774"
LOCATIONS = "Johannesburg and Ermelo"
EMAIL = "hello@axchannels.co.za"

# Google Business Profile: "AX-Channels - Web design Ermelo"
GOOGLE_REVIEWS = ("https://www.google.com/maps/place/AX-Channels+-+Web+design+Ermelo/@-26.3910875,28.9882144,15z/"
                  "data=!4m8!3m7!1s0x2bd807df35fbe25:0x9ce1c1142f0bbca2!8m2!3d-26.3910875!4d28.9882144!9m1!1b1!16s%2Fg%2F11w4tw10qs")
GOOGLE_MAPS = "https://maps.google.com/?cid=11304528832109460642"  # permanent link to the listing
# Rating and review count on the Google Business Profile, as given by the owner (7 Dec 2026).
GOOGLE_RATING, GOOGLE_COUNT = "5.0", 16
REVIEWS_LINK = f'href="{GOOGLE_REVIEWS}" target="_blank" rel="noopener"'
# appended inside review links: the visible words stay the start of the accessible name
REVIEWS_SR = '<span class="sr-only"> (opens Google reviews in a new tab)</span>'

# slug, short name (the five service pages, in the order used everywhere)
SERVICE_LINKS = [
    ("website-design-development", "Website design &amp; development"),
    ("ui-ux-design", "UI/UX &amp; product design"),
    ("saas-dashboard-design", "SaaS &amp; enterprise dashboards"),
    ("mobile-app-design", "Mobile application design"),
    ("branding-graphic-design", "Branding &amp; graphic design"),
]

# one-line summaries (mega menu and the services overview) and the image for each service
SERVICE_BLURBS = {
    "website-design-development": ("Corporate sites, landing pages, e-commerce and CMS websites.", "svc-web"),
    "ui-ux-design": ("User flows, wireframes, prototypes and design systems.", "svc-ux"),
    "saas-dashboard-design": ("Admin, operational and role-based dashboards.", "svc-saas"),
    "mobile-app-design": ("iOS and Android app UI/UX, flows and prototypes.", "svc-mobile"),
    "branding-graphic-design": ("Logos, identity systems, guidelines and graphics.", "svc-brand"),
}


def wa_link(topic=None):
    """WhatsApp link with a pre-filled message, optionally about one service."""
    from urllib.parse import quote
    msg = f"Hi AX-Channels, I'd like to talk about {topic}." if topic else "Hi AX-Channels, I'd like to talk about a project."
    return f"{WA_BASE}?text=" + quote(msg)


def esc(text):
    """Escape plain text for HTML."""
    import html
    return html.escape(text, quote=False)


def wa_msg(msg):
    """WhatsApp link with an exact pre-filled message."""
    from urllib.parse import quote
    return f"{WA_BASE}?text=" + quote(msg)


ACRONYMS = ("UI/UX", "SaaS")


def lower_first(name):
    """'Website design' -> 'website design', but 'UI/UX …' and 'SaaS …' keep their casing."""
    return name if name.startswith(ACRONYMS) else name[:1].lower() + name[1:]


def plain(html):
    return html.replace("&amp;", "&").replace("<i>", "").replace("</i>", "")


ORG = {
    "@type": "ProfessionalService",
    "@id": f"{SITE}/#studio",
    "name": "AX-Channels",
    "url": f"{SITE}/",
    "logo": f"{SITE}/favicon.svg",
    "image": f"{SITE}/assets/img/og/home.jpg",
    "description": "A South African digital design studio specialising in UX, UI and digital solutions: websites, mobile apps, SaaS and enterprise dashboards, and brand identity.",
    "email": EMAIL,
    "telephone": PHONE_CALL,
    "areaServed": {"@type": "Country", "name": "South Africa"},
    "address": [
        {"@type": "PostalAddress", "addressLocality": "Johannesburg", "addressRegion": "Gauteng", "addressCountry": "ZA"},
        {"@type": "PostalAddress", "addressLocality": "Ermelo", "addressRegion": "Mpumalanga", "addressCountry": "ZA"},
    ],
    "sameAs": [GOOGLE_MAPS],
    "contactPoint": {"@type": "ContactPoint", "contactType": "customer service", "telephone": PHONE_CALL,
                     "description": "WhatsApp and calls", "areaServed": "ZA", "availableLanguage": "en"},
}


def ld(*objs):
    """JSON-LD script tags for structured data."""
    return "".join(
        '\n  <script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", **o}, ensure_ascii=False) + "</script>"
        for o in objs)


def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": n, "name": name, "item": f"{SITE}/{href}"} for n, (name, href) in enumerate(items, 1)]}
WA = "https://wa.me/27601020774?text=Hi%20AX-Channels%2C%20I%27d%20like%20to%20talk%20about%20a%20project."

# 16x16 icons, stroke 1.7, round caps and joins
def svg(body, cls="i", size=13):
    return (f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 16 16" fill="none" stroke="currentColor" '
            f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>')
NE = svg('<path d="M4.5 11.5l7-7M5.5 4.5h6v6"/>')
DOWN = svg('<path d="M8 3v10M4 9l4 4 4-4"/>', "i i--down", 10)
I_WA = svg('<path d="M8 1.8a6.2 6.2 0 0 0-5.4 9.3L1.8 14.2l3.2-.8A6.2 6.2 0 1 0 8 1.8z"/><path d="M6 5.6c.3 2.1 1.8 3.8 4 4.4l.9-1.1-1.4-.8-.6.6c-.8-.4-1.4-1-1.8-1.8l.6-.6-.8-1.4z" stroke-width="1.2"/>', "i i--wa", 16)
STAR = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 1.2l2 4.3 4.7.5-3.5 3.2 1 4.6L8 11.4 3.8 13.8l1-4.6L1.3 6l4.7-.5z"/></svg>'
STARS = f'<span class="stars" aria-hidden="true">{STAR * 5}</span>'


def esc_lines(lines, dim_from=None):
    """Title lines; lines from index dim_from on are the dimmed second clause."""
    out = []
    for n, ln in enumerate(lines):
        inner = f"<i>{ln}</i>" if dim_from is not None and n >= dim_from else ln
        out.append(f'<span class="ln"><span>{inner}</span></span>')
    return " ".join(out)  # the space keeps words apart in extracted text; .ln is display:block


# Share images: assets/img/og/<key>.jpg, rendered by assets/art/illustrations/og.js from og-pages.json
OG_PAGES = json.loads((ROOT / "assets/art/illustrations/og-pages.json").read_text())


def og_key(path):
    """og-pages.json key for a page path: index -> home, work/cmaxx.html -> work-cmaxx; home when there is none."""
    key = path.replace(".html", "").replace("/", "-") or "home"
    return key if key in OG_PAGES else "home"


def og_url(path):
    return f"{SITE}/assets/img/og/{og_key(path)}.jpg"


# Google Analytics 4 Measurement ID ("G-XXXXXXXXXX"). Empty = no analytics, no cookie
# banner and no cookies at all. When set, assets/js/consent.js shows the cookie banner and
# loads GA4 only after the visitor accepts (POPIA; Google Consent Mode v2). The privacy
# policy switches to its analytics wording automatically (tools/legal_pages.py).
GA4_ID = ""

# Fallback for hosts that do not redirect to HTTPS themselves (.htaccess and _headers do
# it on the server): send http:// and www. visits to the canonical https:// address.
HTTPS_JS = ("(function(l){if(/(^|\\.)axchannels\\.co\\.za$/.test(l.hostname)&&(l.protocol==='http:'||l.hostname!=='axchannels.co.za'))"
            "l.replace('https://axchannels.co.za'+l.pathname+l.search+l.hash)})(location);")


def analytics_head():
    if not GA4_ID:
        return ""
    return (f'\n  <script>window.AX_GA4 = "{GA4_ID}";</script>'
            f'\n  <script src="assets/js/consent.js?v={V}" defer></script>')


# Preloader: once per browser session, on the first page opened. Shown for at least
# ~0.9s so it never flashes, lifted as soon as the document is ready, and never kept
# longer than 3.5s. Without scripts it never appears. 'ax:ready' tells main.js to
# start the reveals as it lifts. (DESIGN.md §8.7)
PRELOAD_JS = ("(function(){var h=document.documentElement,s;try{s=sessionStorage;if(s.getItem('ax-pl'))return;s.setItem('ax-pl','1')}catch(e){return}"
              "h.classList.add('is-loading');var t0=Date.now(),done=function(){if(h.classList.contains('is-loaded'))return;"
              "h.classList.add('is-loaded');document.dispatchEvent(new Event('ax:ready'));"
              "setTimeout(function(){h.classList.remove('is-loading','is-loaded')},1300)};"
              "document.addEventListener('DOMContentLoaded',function(){setTimeout(done,Math.max(0,900-(Date.now()-t0)))});setTimeout(done,3500)})();")


def head(title, desc, page_cls, preload="", path="", jsonld="", robots="index, follow, max-image-preview:large"):
    url = f"{SITE}/{path}"
    og = OG_PAGES[og_key(path)]
    og_alt = esc(f"AX-Channels: {og['title']}")
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <script>{HTTPS_JS}</script>
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{url}">
  <meta name="robots" content="{robots}">
  <meta property="og:site_name" content="AX-Channels">
  <meta property="og:locale" content="en_ZA">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="{og_url(path)}">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{og_alt}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="{og_url(path)}">
  <meta name="twitter:image:alt" content="{og_alt}">
  <meta name="theme-color" content="#0a0a0a">
  <link rel="icon" href="favicon.ico" sizes="48x48">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="apple-touch-icon.png">
  <link rel="manifest" href="site.webmanifest">
  <link rel="preload" href="assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
{preload}
  <link rel="stylesheet" href="assets/css/styles.css?v={V}">
  <script>if (!matchMedia('(prefers-reduced-motion: reduce)').matches) document.documentElement.classList.add('motion');</script>
  <script>{PRELOAD_JS}</script>{analytics_head()}{jsonld}
</head>
<body class="{page_cls}">
  <div class="preloader" aria-hidden="true"><p class="preloader__mark">AX-Channels<sup>®</sup></p><span class="preloader__line"><i></i></span></div>
  <a class="skip-link" href="#main">Skip to content</a>
'''


def tabs(active, home, cta=True, contact_href="#contact"):
    h = "" if home else "index.html"
    items = [("Home", f"{h}#home" if home else "index.html", "home"),
             ("About", "about.html", "about"),
             ("Services", "services.html", "services"),
             ("Work", "work.html", "work"),
             ("Contact", "contact.html", "contact")]
    links = []
    for label, href, key in items:
        cur = ' is-active" aria-current="page' if key == active else ""
        if key != "services":
            links.append(f'<a class="tab{cur}" href="{href}" data-key="{key}">{label}</a>')
            continue
        chevron = svg('<path d="M4 6l4 4 4-4"/>', "i i--chev", 10)
        items_html = "".join(
            f'<li><a class="mega__item" href="{slug}.html"><span class="mega__no">{n:02d}</span>'
            f'<span class="mega__txt"><strong>{name}</strong><small>{SERVICE_BLURBS[slug][0]}</small></span>{NE}</a></li>'
            for n, (slug, name) in enumerate(SERVICE_LINKS, 1))
        links.append(f'''<div class="tab-mega" data-mega>
        <button type="button" class="tab{cur.replace('" aria-current="page', '')}" data-key="{key}" aria-expanded="false" aria-controls="mega-services">{label} {chevron}</button>
        <div class="mega" id="mega-services">
          <div class="mega__head"><p class="eyebrow">Services</p><a class="btn btn--line" href="services.html">All services {NE}</a></div>
          <ul class="mega__list">{items_html}</ul>
          <a class="mega__feature" href="services.html#choose">
            <img src="{ILLO_DIR}/svc-saas-dark.svg" width="1600" height="1000" alt="" loading="lazy" decoding="async">
            <span class="mega__plate"><strong>Not sure which you need?</strong><small>Start from what you want to achieve.</small></span>
          </a>
        </div>
      </div>''')
    return f'''
  <header class="site-header">
    <nav class="tabs" aria-label="Primary">
      <a class="tab tab--brand" href="{'#home' if home else 'index.html'}" aria-label="AX-Channels home">AX-Channels<sup>®</sup></a>
      {''.join(links)}
    </nav>
    {f'<a class="btn tabs-cta" href="{contact_href}">Start a project {NE}</a>' if cta else ''}
  </header>
'''


def contact(surface="", headline=None, actions="", eyebrow="Start a project", intro="",
            note="We reply within 24 working hours."):
    headline = headline or "Have a project in mind? <i>Let's talk.</i>"
    note_html = f'\n          <p class="say__note reveal">{note}</p>' if note else ""
    return f'''
    <!-- ============ CONTACT ============ -->
    <section class="section contact{surface}" id="contact" aria-labelledby="contact-title">
      <div class="contact__dots" aria-hidden="true">{img("contact-dots", [900, 1600], 1600, 1598, "", "(max-width: 899px) 140vw, 70vw")}</div>
      <div class="container">
        <div class="say">
          <p class="eyebrow reveal">{eyebrow}</p>
          <h2 class="say__t reveal" id="contact-title">{headline}</h2>{intro}{note_html}{actions}
        </div>
        <ul class="talk reveal" aria-label="Ways to contact us">
          <li><a class="row" href="{WA}" target="_blank" rel="noopener">
            <span class="label">WhatsApp or call</span>
            <span class="talk__value"><strong>WhatsApp or call: {PHONE_TEXT}</strong><span class="talk__note">The quickest way to start a conversation.</span></span>
            <span class="btn"><span class="txt">WhatsApp AX-Channels</span> {NE}<span class="sr-only"> (opens in a new tab)</span></span>
          </a></li>
          <li><a class="row" href="mailto:hello@axchannels.co.za">
            <span class="label">Email</span>
            <span class="talk__value"><strong>hello@<wbr>axchannels.co.za</strong><span class="talk__note">Send a brief, a question or a request for a quote.</span></span>
            <span class="btn btn--line"><span class="txt">Write to us</span> {NE}</span>
          </a></li>
        </ul>
      </div>
    </section>
'''


# Footer social profiles: (name, url). The Social column appears once this list has entries.
SOCIAL = [
    ("LinkedIn", "https://www.linkedin.com/company/ax-channels-design-studio/"),
    # Facebook: add ("Facebook", "<full page URL with ?id=...>") once the complete link is known
    ("Instagram", "https://www.instagram.com/axchannels_webdesign/"),
]
FOOT_SERVICES = [
    ("website-design-development", "Website Design &amp; Development"),
    ("ui-ux-design", "UI/UX &amp; Product Design"),
    ("mobile-app-design", "Mobile App Design"),
    ("saas-dashboard-design", "SaaS &amp; Enterprise Systems"),
    ("branding-graphic-design", "Branding &amp; Digital Identity"),
]


def foot(home, contact_href="#contact"):
    social = ""
    if SOCIAL:
        links = "".join(f'<li><a href="{url}" target="_blank" rel="noopener">{name}<span class="sr-only"> (opens in a new tab)</span></a></li>'
                        for name, url in SOCIAL)
        social = f'''
        <nav aria-label="Social">
          <p class="eyebrow">Social</p>
          <ul>{links}</ul>
        </nav>'''
    return f'''  </main>

  <footer class="foot">
    <div class="container">
      <div class="foot__grid{' foot__grid--social' if SOCIAL else ''}">
        <div class="foot__brand">
          <p class="foot__name reveal">AX-Channels<sup>®</sup></p>
          <p>Digital design and development for businesses across South Africa.</p>
        </div>
        <nav aria-label="Explore">
          <p class="eyebrow">Explore</p>
          <ul>
            <li><a href="index.html">Home</a></li>
            <li><a href="about.html">About</a></li>
            <li><a href="work.html">Our Work</a></li>
            <li><a href="services.html">Services</a></li>
            <li><a href="contact.html">Contact</a></li>
          </ul>
        </nav>
        <nav aria-label="Services">
          <p class="eyebrow">Services</p>
          <ul>{''.join(f'<li><a href="{slug}.html">{name}</a></li>' for slug, name in FOOT_SERVICES)}</ul>
        </nav>
        <div>
          <p class="eyebrow">Contact</p>
          <ul>
            <li><a href="mailto:hello@axchannels.co.za">hello@axchannels.co.za</a></li>
            <li><a href="{WA}" target="_blank" rel="noopener">{PHONE_TEXT}<span class="sr-only"> (WhatsApp, opens in a new tab)</span></a></li>
            <li class="foot__fact">Johannesburg and Ermelo, South Africa</li>
          </ul>
        </div>
        <nav aria-label="Documents">
          <p class="eyebrow">Documents</p>
          <ul>
            <li><a class="foot__doc" href="assets/docs/ax-channels-company-profile.pdf" target="_blank" rel="noopener">Company profile<span class="foot__meta">PDF, 380 KB</span><span class="sr-only"> (opens in a new tab)</span></a></li>
          </ul>
        </nav>{social}
      </div>
      <div class="strip strip--foot">
        <span>© <span data-year>2026</span> AX-Channels. All rights reserved.</span>
        <span class="foot__legal"><a href="privacy.html">Privacy Policy</a> · <a href="terms.html">Terms of Service</a>{' · <button class="foot__cookie" type="button" data-consent-open>Cookie settings</button>' if GA4_ID else ''}</span>
        <a href="#main">Back to top <span class="glyph">{svg('<path d="M8 13V3M4 7l4-4 4 4"/>', "", 10)}</span></a>
      </div>
    </div>

    <a class="btn wa-fab" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp us: chat with AX-Channels on 060 102 0774 (opens in a new tab)">{I_WA}<span class="txt">WhatsApp us</span> {NE}</a>
  </footer>


  <script src="assets/js/main.js?v={V}" defer></script>
</body>
</html>
'''


# ---------------------------------------------------------------- mockups
def browser(url):
    return (f'<div class="mock-browser"><div class="mb-bar"><i></i><i></i><i></i><span>{url}</span></div>'
            '<div class="mb-page"><div class="mb-nav"><b></b><span></span><span></span><span></span><em></em></div>'
            '<div class="mb-hero"><span class="l1"></span><span class="l2"></span><span class="l3"></span><em></em></div>'
            '<div class="mb-cards"><span></span><span></span><span></span></div></div></div>')
PHONE = ('<div class="mock-phone"><div class="mp-notch"></div><div class="mp-map"><svg viewBox="0 0 200 160" preserveAspectRatio="none">'
         '<path class="route" d="M20 140 C 60 120, 50 70, 100 70 S 150 30, 180 20" fill="none" stroke-width="4" stroke-linecap="round"/>'
         '<circle cx="20" cy="140" r="7"/><circle cx="180" cy="20" r="7"/></svg></div>'
         '<div class="mp-sheet"><span class="l1"></span><span class="l2"></span><div class="mp-row"><em></em><em></em></div><b>Book ride</b></div></div>')
PHONE2 = '<div class="mock-phone mock-phone-2"><div class="mp-notch"></div><div class="mp-list"><span></span><span></span><span></span><span></span></div></div>'
DASH = ('<div class="mock-dash"><div class="md-side"><b></b><span></span><span></span><span></span><span></span></div><div class="md-main">'
        '<div class="md-kpis"><span><em></em><i></i></span><span><em></em><i></i></span><span><em></em><i></i></span></div>'
        '<div class="md-charts"><div class="md-bars">' + ''.join(f'<i style="--h:{h}"></i>' for h in (.45, .7, .55, .9, .65, .8, 1)) +
        '</div><div class="md-line"><svg viewBox="0 0 200 100" preserveAspectRatio="none">'
        '<path class="area" d="M0 80 L30 62 L60 70 L90 40 L120 48 L150 22 L200 12 L200 100 L0 100Z"/>'
        '<path class="line" d="M0 80 L30 62 L60 70 L90 40 L120 48 L150 22 L200 12" fill="none" stroke-width="3"/></svg></div></div></div></div>')


def img(name, widths, w, h, alt="", sizes="100vw", extra='loading="lazy"', pos=None):
    srcset = ", ".join(f"assets/img/{name}-{x}.webp {x}w" for x in widths)
    style = f' style="--pos: {pos}"' if pos else ""
    return (f'<img src="assets/img/{name}-{widths[-1]}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{alt}" {extra} decoding="async"{style}>')


# ================================================================ HOME
# Unconfirmed placeholder pages kept on disk only (unlinked, noindex, out of the sitemap).
LEGACY_CASES = [
    ("Meridian Capital", "2025", ["Corporate website", "Brand identity", "CMS"],
     "A financial services brand that needed to look as established online as it is in the boardroom.",
     "CMS-powered corporate site, identity system and brand guidelines", "Web · Desktop &amp; mobile", browser("meridiancapital.co.za"), " paper"),
    ("Umoya Mobility", "2025", ["Mobile app UI/UX", "Design system", "Prototyping"],
     "A mobility service made simple enough to book, track and pay for in a few taps.",
     "iOS &amp; Android flows, interactive prototypes and developer handoff", "Mobile · iOS &amp; Android", PHONE + PHONE2, ""),
]


# ---------------------------------------------------------------- home: content
# Services as presented on the home page (names follow the studio's positioning;
# each links to its existing service page). Only what the service pages offer.
HOME_SERVICES = [
    ("website-design-development", "Website Design &amp; Development",
     "Professional websites that present your services clearly and make it easy for customers to get in touch.",
     "Includes corporate and business websites, landing pages, e-commerce websites, redesigns and improvements."),
    ("ui-ux-design", "UI/UX &amp; Product Design",
     "Digital products shaped around user needs, business requirements and implementation.",
     "Includes discovery, user flows, wireframes, UI design, interactive prototypes, design systems and developer handoff."),
    ("mobile-app-design", "Mobile App Design",
     "Mobile experiences planned and designed before development.",
     "Includes app UX/UI, app structure and journeys, interactive prototypes, iOS and Android interface design, and developer handoff."),
    ("saas-dashboard-design", "SaaS &amp; Enterprise Systems",
     "Interfaces that make complex software and operational systems easier to use.",
     "Includes SaaS interfaces, ERP and business dashboards, operational systems, data visualisation and design systems."),
    ("branding-graphic-design", "Branding &amp; Digital Identity",
     "Consistent identities across digital platforms and business communications.",
     "Includes brand identity, logos, brand guidelines, business stationery and digital brand assets."),
]
HOME_EXPECT = [
    ("Business understanding", "We consider your objectives and requirements before deciding what to create."),
    ("A collaborative process", "You're involved in important decisions, with opportunities to review the work and provide feedback."),
    ("Clear communication", "We keep you informed about progress, decisions and what happens next."),
]

HOME_PROCESS = [
    ("Discover", "We learn about your business, goals, customers and requirements."),
    ("Define", "We agree the scope, approach, deliverables, timeline and cost before work begins."),
    ("Design", "We develop the structure, user experience and visual direction, with review points for your feedback."),
    ("Build or hand off", "Websites are developed and tested. App and product designs are handed to your developers with prototypes and documentation."),
    ("Deliver and support", "We hand over the agreed deliverables and explain what you have. Ongoing support can be arranged."),
]
FORM_SERVICES = ["Website Design &amp; Development", "UI/UX &amp; Product Design", "Mobile App Design",
                 "SaaS &amp; Enterprise Systems", "Branding &amp; Digital Identity", "Not sure yet"]


ILLO_DIR = "assets/art/illustrations/svg"


def illo(stem, alt="", tone="dark", cls="", attrs=""):
    """Line illustration. assets/js/illustrations.js fetches svg/<stem>.svg and inlines it, so it
    takes the colours of the section it sits in and can animate. Without scripts, the noscript
    image shows the fixed dark or light file (tone). alt="" marks it decorative: the wrapper is
    aria-hidden. With alt, illustrations.js gives the inline SVG role="img" and a <title>."""
    extra = f' data-illo-alt="{alt}"' if alt else ' aria-hidden="true"'
    return (f'<div class="illo-wrap{" " + cls if cls else ""}" data-illo="{stem}"{extra}{attrs}>'
            f'<noscript><img src="{ILLO_DIR}/{stem}-{tone}.svg" alt="{alt}" width="1600" height="1000"></noscript></div>')


def shot_img(name, widths, ratio, alt, sizes, extra='loading="lazy"'):
    w = widths[-1]
    return img(name, widths, w, round(w * ratio), alt, sizes, extra)


# Owner-supplied figures (5 Dec 2026). Publish exactly as given.
ACHIEVEMENTS = [
    ("25", "%", "Reduction in customer support tickets"),
    ("50", "%", "Increase in task success"),
    ("60", "%", "Less design-to-development friction"),
    ("1,500", "+", "Household surveys and interviews across 22+ Johannesburg communities"),
]


def achievements():
    """Latest achievements band: shares the About section's rule grid and type scale."""
    items = "".join(
        f'<li class="stat reveal" style="--d: {i}"><p class="stat__n"><span data-count="{n.replace(",", "")}">{n}</span><span class="stat__u">{u}</span></p><p class="stat__l">{l}</p></li>'
        for i, (n, u, l) in enumerate(ACHIEVEMENTS))
    return f'''
    <!-- ============ LATEST ACHIEVEMENTS ============ -->
    <section class="section achieve" id="achievements" aria-labelledby="achieve-title">
      <div class="container">
        <h2 class="eyebrow reveal" id="achieve-title">Latest achievements</h2>
        <ul class="stats" data-stats>{items}</ul>
      </div>
    </section>
'''


def enquiry_form():
    """WhatsApp enquiry form (assets/js/main.js builds the message and opens wa.me)."""
    opts = "".join(f'<option>{o}</option>' for o in FORM_SERVICES)
    return f'''
          <form class="enquiry reveal" data-wa-form="{WA_BASE}" novalidate aria-labelledby="enquiry-title">
            <h3 class="sr-only" id="enquiry-title">Project enquiry</h3>
            <div class="field">
              <label for="f-name">Your name <span class="field__req">(required)</span></label>
              <input id="f-name" name="name" type="text" autocomplete="name" required minlength="2" maxlength="80" data-min="2"
                     data-msg-empty="Please enter your name." data-msg-short="Please enter your full name (at least 2 characters)." aria-describedby="f-name-err">
              <p class="field__err" id="f-name-err" hidden></p>
            </div>
            <div class="field">
              <label for="f-biz">Business name <span class="field__opt">(optional)</span></label>
              <input id="f-biz" name="business" type="text" autocomplete="organization" maxlength="120">
            </div>
            <div class="field">
              <label for="f-svc">Service needed</label>
              <select id="f-svc" name="service">{opts}</select>
            </div>
            <div class="field field--wide">
              <label for="f-msg">About your project <span class="field__req">(required)</span></label>
              <textarea id="f-msg" name="project" rows="5" required minlength="20" maxlength="1500" data-min="20"
                        data-msg-empty="Please tell us a little about your project." data-msg-short="Please add a little more detail (at least 20 characters), such as what you need and by when."
                        data-msg-links="Please keep links to two or fewer; you can share more in WhatsApp." aria-describedby="f-msg-err f-msg-hint"></textarea>
              <p class="field__hint" id="f-msg-hint">What you need, who it's for and any timing. 20 to 1,500 characters.</p>
              <p class="field__err" id="f-msg-err" hidden></p>
            </div>
            <div class="field field--trap" aria-hidden="true">
              <label for="f-website">Leave this field empty</label>
              <input id="f-website" name="website" type="text" tabindex="-1" autocomplete="off">
            </div>
            <div class="field field--wide enquiry__foot">
              <p class="sr-only" role="status" data-form-status></p>
              <button class="btn" type="submit">Continue in WhatsApp {NE}<span class="sr-only"> (opens in a new tab)</span></button>
              <p class="enquiry__help">This opens WhatsApp with your details filled in. Your message is sent when you press send in WhatsApp. Prefer email? Write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
            </div>
          </form>'''


MARQUEE = ["Websites", "UI/UX design", "Mobile apps", "SaaS &amp; dashboards", "Branding"]


def interlude():
    """Full-bleed photograph between Services and Client experiences; cinema.js opens it out as you scroll."""
    return f'''
    <!-- ============ INTERLUDE ============ -->
    <section class="interlude" aria-labelledby="interlude-title" data-interlude>
      <div class="interlude__frame">
        {img("city-aerial", [480, 800, 1200, 1600, 2176], 2176, 2720, "Aerial view of a city grid in black and white", "100vw", 'loading="lazy"')}
      </div>
      <div class="interlude__text">
        <p class="eyebrow">Johannesburg · Ermelo</p>
        <h2 class="interlude__t" id="interlude-title">Based in Johannesburg and Ermelo. <i>Working with businesses across South Africa.</i></h2>
      </div>
    </section>
'''


# Home mockup slider: the owner's device mockups, labelled by the kind of work.
# (image name, widths, label, alt text)
MOCKUPS = [
    ("mk-cmaxx-web", [640, 1200], "Website", "A business website for a WiFi and network company, open on a laptop"),
    ("finos-cashflow", [800, 1400], "Dashboard", "A cash-flow dashboard with a bar chart, open on a laptop"),
    ("mk-fleet-app", [640, 1200], "Mobile app", "A fleet tracking app on a phone, showing a truck and a Get started button"),
    ("mk-studio-web", [640, 1200], "Website", "A studio website about next-generation digital experiences, on a laptop"),
    ("mk-bank-app", [640, 1200], "Mobile app", "A bank selection screen in a dark mobile app"),
    ("finos-decision", [800, 1400], "Dashboard", "A property purchase decision screen in a finance dashboard, on a laptop"),
    ("mk-logistics-web", [640, 1200], "Website", "A website for a coal and bulk mineral logistics company, open on a laptop"),
    ("mk-coach-app", [640, 1200], "Mobile app", "A coaching chat app on a phone resting on a concrete block"),
    ("mk-fashion-web", [640, 1200], "Website", "A fashion store website open on a laptop on a chair"),
    ("finos-scenario", [800, 1400], "Dashboard", "A scenario builder screen in a finance dashboard, on a laptop"),
    ("mk-property-app", [640, 1000], "Mobile app", "A rent and utilities app on a phone standing on a concrete plinth"),
    ("mk-phone-web", [640, 1200], "Website", "A business website on a phone, shown at mobile size"),
    ("finos-transactions", [800, 1400], "Dashboard", "A transactions table in a finance dashboard, on a laptop"),
    ("mk-cmaxx-mobile", [640, 1000], "Website", "A website welcome screen on a phone, shown at mobile size"),
    ("finos-investments", [800, 1400], "Dashboard", "An investments table in a finance dashboard, on a laptop on a table"),
    ("finos-risk", [800, 1400], "Dashboard", "A portfolio risk screen in a finance dashboard, on a laptop"),
]


def hero_rating():
    """The Google rating in the hero index row (home and service pages)."""
    return (f'<a class="hx__rate" {REVIEWS_LINK}><span class="hx__score">{GOOGLE_RATING}</span>'
            f'<span class="hx__rate-m"><span class="stars stars--rate" aria-hidden="true">{STAR * 5}</span>'
            f'<span>Rated {GOOGLE_RATING} out of 5 from {GOOGLE_COUNT} Google reviews{REVIEWS_SR}</span></span></a>')


HERO_NOTE = "We reply within 24 working hours. Based in Johannesburg and Ermelo, working with businesses across South Africa."


def mockups():
    """Auto-sliding band of device mockups (DESIGN.md §7, Mockup slider). The track is
    repeated once for a seamless loop; the copy is hidden from assistive technology."""
    def cards(copy):
        return "".join(
            f'\n            <li class="mk__card"><figure><div class="mk__img">'
            f'{img(n, w, 1200, 900, "" if copy else alt, "(max-width: 599px) 78vw, (max-width: 1099px) 46vw, 30vw")}'
            f'</div><figcaption>{label}</figcaption></figure></li>'
            for n, w, label, alt in MOCKUPS)
    return f'''
    <!-- ============ MOCKUP SLIDER ============ -->
    <section class="mk panel paper" aria-labelledby="mk-title" data-mk>
      <div class="mk__head">
        <h2 class="mk__t reveal" id="mk-title">Designed for screens <i>your customers use.</i></h2>
        <div class="mk__aside reveal">
          <p>Websites, mobile apps and dashboards we have designed for South African businesses and for FINOS, our own product concept.</p>
          <button class="btn btn--line mk__toggle" type="button" aria-pressed="false" data-mk-toggle>Pause the slider</button>
        </div>
      </div>
      <div class="mk__viewport">
        <ul class="mk__track" aria-label="Device mockups">{cards(False)}
        </ul>
        <ul class="mk__track" aria-hidden="true">{cards(True)}
        </ul>
      </div>
    </section>
'''


def marquee():
    """Decorative moving band of the service lines (aria-hidden: the services are listed above)."""
    run = "".join(f'<span>{m}</span><i></i>' for m in MARQUEE)
    return f'''
    <div class="marquee" aria-hidden="true" data-marquee><div class="marquee__track"><div>{run}</div><div>{run}</div></div></div>
'''


def includes_list(sentence):
    """'Includes a, b and c.' -> ['a', 'b', 'c'] (the tag list on a service card)."""
    body = sentence.removeprefix("Includes ").rstrip(".")
    head, _, last = body.rpartition(" and ")
    items = [t.strip() for t in head.split(",")] + [last.strip()] if head else [body]
    return [t[0].upper() + t[1:] for t in items if t]


def home():
    expect = "".join(f'<li class="why__item reveal" style="--d: {i}"><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(HOME_EXPECT))
    import service_pages
    svc_cards = "".join(service_pages.service_card(sys.modules[__name__], n, slug, name, desc, includes_list(inc), "h3")
                        for n, (slug, name, desc, inc) in enumerate(HOME_SERVICES))
    steps = "".join(
        f'<li class="reveal" style="--d: {i}"><span class="step-no">{i + 1:02d}</span><h3>{t}</h3><p>{d}</p></li>'
        for i, (t, d) in enumerate(HOME_PROCESS))
    work_cards = "".join(project_card(k) for k in ("cmaxx", "lash", "finos"))
    from testimonials import TESTIMONIALS
    proof_quotes = testimonials_section(TESTIMONIALS[:6], False) if TESTIMONIALS else ""
    title = "AX-Channels | Web Design &amp; UI/UX Studio, South Africa"
    desc = ("AX-Channels designs and develops websites and designs mobile apps and SaaS interfaces for businesses "
            "in Johannesburg, Ermelo and across South Africa.")
    hero_wa = wa_msg("Hi AX-Channels, I'd like to discuss a project.")
    return head(title, desc, "home", "", "", jsonld=ld(ORG, {"@type": "WebSite", "name": "AX-Channels", "url": f"{SITE}/"})) + tabs("home", True) + f'''
  <main id="main">
    <!-- ============ HERO ============
         The headline is the visual; the live channels field runs through it and on to the
         edge (DESIGN.md §7, Hero). Below the rule: what we do, how to start, where to go. -->
    <section class="hx" id="home" aria-labelledby="hero-title">
      <div class="hx__stage">
        <div class="hx__field hx__field--dots" data-dots aria-hidden="true">{img("contact-dots", [900, 1600], 1600, 1598, "", "(max-width: 899px) 120vw, 60vw", 'fetchpriority="low"')}</div>
        <p class="eyebrow hx__eyebrow reveal">Digital design &amp; development studio, South Africa</p>
        <h1 class="hero__t hx__t" id="hero-title">Websites and digital products <i>for South African businesses.</i></h1>
      </div>
      <div class="hx__index reveal" style="--d: 5">
        <p class="hx__lede">We design and develop business websites, and design mobile apps, dashboards and software interfaces. Every project starts with understanding your business, and the scope and cost are agreed before work begins.</p>
        <div class="hx__act">
          <div class="btn-row">
            <a class="btn" href="{hero_wa}" target="_blank" rel="noopener">Discuss your project {NE}<span class="sr-only"> (opens WhatsApp in a new tab)</span></a>
            <a class="btn btn--line" href="#work">Explore our work {NE}</a>
          </div>
          <p class="hx__note">{HERO_NOTE}</p>
        </div>
        {hero_rating()}
      </div>
    </section>
''' + mockups() + achievements() + f'''
    <!-- ============ APPROACH ============ -->
    <section class="section intro" id="about" aria-labelledby="about-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">About AX-Channels</p>
          <h2 class="home-t reveal" id="about-title">Good digital work <i>starts with understanding.</i></h2>
          <div class="section-aside reveal">
            <p class="lede">Your business has its own goals, customers and ways of working. The right digital solution should take all of that into account.</p>
            <div class="intro__more">
              <p>Before recommending a direction, we take time to understand what you're trying to achieve, where the challenges are and what your customers need.</p>
              <p>That understanding shapes how we approach the work, from the structure of a business website to the experience of a mobile app or the interface of a complex business system.</p>
            </div>
            <a href="about.html" class="btn btn--line">About the studio {NE}</a>
          </div>
        </div>
        <div class="expect">
          <p class="eyebrow reveal" id="expect-title">What you can expect</p>
          <ul class="why why--3" aria-labelledby="expect-title">{expect}</ul>
        </div>
      </div>
    </section>

    <!-- ============ WORK ============ -->
    <section class="section panel paper" id="work" aria-labelledby="work-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Selected work</p>
          <h2 class="home-t reveal" id="work-title">Client projects and <i>an independent product concept.</i></h2>
          <div class="section-aside reveal">
            <p class="lede">Websites for South African businesses, a fleet logistics app designed for a client, and FINOS, our own fintech product concept.</p>
          </div>
        </div>
        <div class="work-grid work-grid--3">{work_cards}
        </div>
        <div class="work-next reveal">
          <a href="work.html" class="btn">See all work {NE}</a>
        </div>
      </div>
    </section>

    <!-- ============ SERVICES ============ -->
    <section class="section" id="services" aria-labelledby="services-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">What we do</p>
          <h2 class="home-t reveal" id="services-title">Digital design <i>and development services.</i></h2>
          <div class="section-aside reveal">
            <p class="lede">From establishing your online presence to designing the systems behind your business, we bring together the skills needed to plan and deliver considered digital solutions.</p>
            <p class="svc-note">Packages and prices are listed on each service page.</p>
            <a href="services.html" class="btn btn--line">View all services {NE}</a>
          </div>
        </div>
        <ol class="svc-cards" aria-label="Services">{svc_cards}
        </ol>
      </div>
    </section>

''' + interlude() + proof_quotes + f'''
    <!-- ============ PROCESS ============ -->
    <section class="section panel paper" id="process" aria-labelledby="process-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Our process</p>
          <h2 class="home-t reveal" id="process-title">A clear process <i>from first conversation to delivery.</i></h2>
        </div>
        <ol class="steps steps--4 steps--5 reveal" id="process-steps">{steps}</ol>
        <p class="steps-close reveal">You'll know what we're working towards, where the project stands and what happens next.</p>
      </div>
    </section>
''' + contact(
        eyebrow="Let's talk about your project",
        headline="Have a project in mind? <i>Let's talk.</i>",
        intro='''
          <div class="say__intro reveal">
            <p class="lede">Whether you have a clear project in mind or an idea you're still exploring, tell us a little about your business and what you need. We'll come back to you with practical next steps.</p>
          </div>''' + enquiry_form(),
        note="") + foot(True)


# ================================================================ CONTACT
def contact_page():
    jsonld = ld({"@type": "ContactPage", "name": "Contact AX-Channels", "url": f"{SITE}/contact.html", "about": {"@id": f"{SITE}/#studio"}},
                crumbs_ld([("Home", ""), ("Contact", "contact.html")]))
    steps = "".join(
        f'<li class="reveal" style="--d: {i}"><span class="step-no">{i + 1:02d}</span><h3>{t}</h3><p>{d}</p></li>'
        for i, (t, d) in enumerate(HOME_PROCESS))
    social = "".join(f'<li><a href="{url}" target="_blank" rel="noopener">{name}<span class="sr-only"> (opens in a new tab)</span></a></li>'
                     for name, url in SOCIAL)
    hello = wa_msg("Hi AX-Channels, I'd like to discuss a project.")
    return head("Contact AX-Channels | Web Design Studio, South Africa",
                "Contact AX-Channels about a website, app, dashboard or brand project. WhatsApp or call 060 102 0774, or email hello@axchannels.co.za. Johannesburg and Ermelo.",
                "page", path="contact.html", jsonld=jsonld) + tabs("contact", False, contact_href="#enquiry") + f'''
  <main id="main">
    <!-- ============ PAGE HERO ============ -->
    <section class="page-hero page-hero--dots" aria-labelledby="contact-page-title">
      <div class="contact__dots" aria-hidden="true">{img("contact-dots", [900, 1600], 1600, 1598, "", "(max-width: 899px) 140vw, 70vw", 'fetchpriority="low"')}</div>
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Contact</p>
          <h1 class="page-title reveal" id="contact-page-title" data-fit>{esc_lines(["Let's talk about", "your project."], 1)}</h1>
          <div class="section-aside reveal">
            <p class="lede">Whether you have a clear project in mind or an idea you're still exploring, tell us a little about your business and what you need. We'll come back to you with practical next steps.</p>
            <div class="btn-row">
              <a class="btn" href="{hello}" target="_blank" rel="noopener">WhatsApp us {NE}<span class="sr-only"> (opens in a new tab)</span></a>
              <a class="btn btn--line" href="mailto:{EMAIL}">Email us {NE}</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ============ ENQUIRY ============ -->
    <section class="section contact-page" id="enquiry" aria-labelledby="enquiry-head">
      <div class="container contact-grid">
        <div class="contact-grid__form">
          <p class="eyebrow reveal">Project enquiry</p>
          <h2 class="home-t reveal" id="enquiry-head">Tell us about <i>your project.</i></h2>{enquiry_form()}
        </div>
        <aside class="contact-details reveal" aria-label="Contact details">
          <dl>
            <div><dt>WhatsApp or call</dt><dd><a href="{WA}" target="_blank" rel="noopener">{PHONE_TEXT}<span class="sr-only"> (WhatsApp, opens in a new tab)</span></a><span>The quickest way to start a conversation.</span></dd></div>
            <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a><span>Send a brief, a question or a request for a quote.</span></dd></div>
            <div><dt>Locations</dt><dd><strong>Johannesburg, Gauteng</strong><strong>Ermelo, Mpumalanga</strong><span>Working with businesses across South Africa, in person or remotely.</span></dd></div>
            <div><dt>Reviews</dt><dd><a {REVIEWS_LINK}>Read our Google reviews{REVIEWS_SR}</a></dd></div>
            <div><dt>Social</dt><dd><ul class="contact-social">{social}</ul></dd></div>
          </dl>
        </aside>
      </div>
    </section>

    <!-- ============ WHAT HAPPENS NEXT ============ -->
    <section class="section panel paper" id="process" aria-labelledby="process-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">What happens next</p>
          <h2 class="home-t reveal" id="process-title">A clear process <i>from first conversation to delivery.</i></h2>
        </div>
        <ol class="steps steps--4 steps--5 reveal">{steps}</ol>
        <p class="steps-close reveal">You'll know what we're working towards, where the project stands and what happens next.</p>
      </div>
    </section>
''' + about_reviews() + foot(False)


# ================================================================ ABOUT
def about_reviews():
    from testimonials import TESTIMONIALS
    return testimonials_section(TESTIMONIALS[:6], False) if TESTIMONIALS else ""


def about():
    return head("About — AX-Channels® Digital Design Studio, South Africa",
                "AX-Channels is a South African digital design and development studio in Johannesburg and Ermelo: websites, UI/UX, mobile apps, SaaS interfaces and branding.",
                "page", path="about.html", jsonld=ld({"@type": "AboutPage", "name": "About AX-Channels", "url": f"{SITE}/about.html", "about": {"@id": f"{SITE}/#studio"}}, crumbs_ld([("Home", ""), ("About", "about.html")]))) + tabs("about", False) + f'''
  <main id="main">
    <!-- ============ PAGE HERO ============ -->
    <section class="page-hero" aria-labelledby="about-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">About AX-Channels</p>
          <h1 class="page-title reveal" id="about-title" data-fit>{esc_lines(["Digital experiences.", "Thoughtfully designed."], 1)}</h1>
          <div class="section-aside reveal">
            <p class="lede">A South African digital design studio specialising in user experience, user interface design and digital solutions for businesses.</p>
            <div class="btn-row">
              <a href="#contact" class="btn">Start a project {NE}</a>
              <a href="work.html" class="btn btn--line">See the work {NE}</a>
            </div>
          </div>
        </div>
        <div class="team">
          <div class="team__text">
            <p class="eyebrow">The team</p>
            <p class="team__t">The people behind <i>AX&#8209;Channels.</i></p>
            <p class="team__p">Working from Johannesburg and Ermelo with businesses across South Africa.</p>
          </div>
          <figure class="team__stage">
            {img("about-team", [560, 900, 1239], 1239, 1077, "The AX-Channels team: two men and a woman looking ahead, smiling", "(max-width: 899px) 100vw, 58vw", 'fetchpriority="high"')}
          </figure>
        </div>
      </div>
    </section>

    <!-- ============ STORY ============ -->
    <section class="section" aria-labelledby="story-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">What we do</p>
          <h2 class="section-title reveal" id="story-title" data-fit>{esc_lines(["Effective products do", "more than look good."], 1)}</h2>
        </div>
        <div class="story-cols">
          <p class="reveal">They should solve problems, simplify interactions, support business operations and make everyday tasks easier for the people who use them. That belief shapes every website, application and system we design.</p>
          <p class="reveal" style="--d: 1">Our work spans business websites, mobile applications, enterprise software and SaaS dashboard systems, alongside branding and visual identity. We combine strategic thinking, user-centred design and practical digital execution to create solutions that serve both business objectives and user needs.</p>
        </div>
      </div>
    </section>

''' + achievements() + f'''
    <!-- ============ MISSION & VISION ============ -->
    <section class="section" aria-label="Mission and vision">
      <div class="container bento">
        <article class="card reveal">
          <p class="eyebrow">Our mission</p>
          <h2 class="section-title">Meaningful, <i>by design.</i></h2>
          <p>We help businesses create meaningful digital experiences through thoughtful design, practical technology and user-centred solutions. We aim to make digital products more accessible, functional and effective by connecting business objectives with the needs of their customers and users.</p>
        </article>
        <article class="card paper reveal" style="--d: 1">
          <p class="eyebrow">Our vision</p>
          <h2 class="section-title">Trusted at home <i>and beyond.</i></h2>
          <p>To be recognised for creating purposeful digital experiences, simplifying complex systems and contributing to better digital products for the businesses we work with.</p>
        </article>
      </div>
    </section>

    <!-- ============ WHAT SETS US APART ============ -->
    <section class="section panel paper" aria-labelledby="values-title">
        <div class="container">
          <div class="section-head">
            <p class="eyebrow reveal">What sets us apart</p>
            <h2 class="section-title reveal" id="values-title" data-fit>{esc_lines(["Five things", "in every project."], 1)}</h2>
          </div>
          <ol class="steps steps--focus">
            <li class="reveal" style="--d: 0"><span class="step-no">01</span><h3>A UX-first mindset</h3><p>We prioritise usability, clarity and functionality rather than treating design as purely visual work.</p></li>
            <li class="reveal" style="--d: 1"><span class="step-no">02</span><h3>Business-focused thinking</h3><p>We consider the commercial and operational objectives behind every project, ensuring that design decisions have a purpose.</p></li>
            <li class="reveal" style="--d: 2"><span class="step-no">03</span><h3>A broader digital perspective</h3><p>Experience across websites, mobile applications, enterprise dashboards and branding lets us approach challenges from multiple angles.</p></li>
            <li class="reveal" style="--d: 3"><span class="step-no">04</span><h3>Practical execution</h3><p>Clear communication, structured processes, realistic project scopes and deliverables that can be implemented.</p></li>
            <li class="reveal" style="--d: 4"><span class="step-no">05</span><h3>Attention to detail</h3><p>Consistency, accessibility, responsive layouts and the small interactions that add up to a better overall experience.</p></li>
          </ol>
        </div>
    </section>

    <!-- ============ HOW WE WORK ============ -->
    <section class="section" aria-labelledby="craft-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">How we work</p>
          <h2 class="section-title reveal" id="craft-title" data-fit>{esc_lines(["Understand first.", "Then design."], 1)}</h2>
          <div class="section-aside reveal"><p class="lede">Good design begins with identifying the problem: business requirements, user needs and implementation realities, considered together.</p></div>
        </div>
        <div class="illo-band">
          {illo("process-gates", "Five stages, Discover, Define, Design, Build and Deliver, as gates along one channel", attrs=' data-illo-scroll')}
        </div>
        <dl class="toolset reveal">
          <div><dt>Industry</dt><dd>Digital design &amp; technology</dd></div>
          <div><dt>Location</dt><dd>Johannesburg, Gauteng and Ermelo, Mpumalanga</dd></div>
          <div><dt>Service area</dt><dd>Nationwide and remote</dd></div>
          <div><dt>Specialisation</dt><dd>UX, UI and digital solutions</dd></div>
          <div><dt>Working model</dt><dd>Remote-first, structured and transparent</dd></div>
        </dl>
      </div>
    </section>

    <!-- ============ WHO WE WORK WITH ============ -->
    <section class="section" aria-labelledby="clients-title">
      <div class="container split-media">
        <div>
          <figure class="band reveal" data-cine="push">
            {img("city-aerial", [480, 800, 1200, 1600], 1600, 2000, "Aerial view of a city grid in monochrome", "(max-width: 899px) 92vw, 40vw", 'loading="lazy"', "50% 50%")}
            <span class="badge badge--glass">Where we work</span>
          </figure>
        </div>
        <div>
          <p class="eyebrow reveal">Who we work with</p>
          <h2 class="section-title reveal" id="clients-title" style="margin-top: 24px" data-fit>{esc_lines(["Businesses at", "every stage."], 1)}</h2>
          <ul class="roles reveal">
            <li><h3>Startups</h3><p>Developing new digital products from the ground up.</p><span class="badge">New product</span></li>
            <li><h3>Small &amp; medium businesses</h3><p>Establishing or strengthening a professional digital presence.</p><span class="badge">Presence</span></li>
            <li><h3>Established businesses</h3><p>Improving existing websites and applications.</p><span class="badge">Improve</span></li>
            <li><h3>Organisations</h3><p>Modernising internal systems and operational tools.</p><span class="badge">Modernise</span></li>
            <li><h3>SaaS &amp; enterprise teams</h3><p>Designing platforms, dashboards and role-based interfaces.</p><span class="badge">Scale</span></li>
          </ul>
        </div>
      </div>
    </section>

    <!-- ============ COMMITMENT ============ -->
    <section class="section panel paper" aria-labelledby="commitment-title">
      <div class="container say">
        <p class="eyebrow reveal" id="commitment-title">Our commitment</p>
        <blockquote class="say__t" data-light>Every business has different objectives, challenges and users. We do not believe in applying the same solution to every project.</blockquote>
        <p class="say__by reveal"><strong>Understand, recommend, deliver.</strong><span>We value transparency, collaboration, quality and long-term relationships.</span></p>
      </div>
    </section>
''' + about_reviews() + contact() + foot(False)


# ================================================================ WORK
# Confirmed projects only (owner, 5 Dec 2026). Never add unconfirmed work.
# key: (name, label, scope, description, link or None, data-cat, visual)
# visual: ("img", name, widths, ratio, alt) or ("plate", label)
PROJECTS = {
    "cmaxx": ("CMAXX WiFi Solutions", "Client project", "Business website design and development.",
              "A corporate website presenting connectivity, infrastructure and technology services.",
              "work/cmaxx.html", "web", ("plate", "Business website")),
    "lash": ("Lash Ramush Investment", "Client project", "Fleet logistics mobile app UX/UI design and interactive prototype.",
             "A mobile app designed for fleet logistics, delivered as an interactive prototype for development.",
             "work/lash-ramush.html", "mobile product", ("plate", "Fleet logistics app")),
    "finos": ("FINOS", "Independent concept", "Fintech SaaS product design.",
              "Our own product concept: a financial command centre with dashboards, decision modelling and a 27-screen prototype.",
              "work/finos.html", "saas product",
              ("img", "home-finos-command", [960, 1600, 2400], 0.625, "FINOS Command Center: net worth, accounts, investments and items that need attention")),
    "mpsik": ("MP Sikhosana Inc", "Client project", "Law firm website.", "", None, "web", ("plate", "Law firm website")),
    "skypro": ("SkyPro Connect", "Client project", "Website, business cards and company portfolio.", "", None, "web brand", ("plate", "Website and brand")),
    "famous": ("Famous Kitchen", "Client project", "Business website.", "", None, "web", ("plate", "Business website")),
    "nonkosi": ("Nonkosi Architecture", "Client project", "Architecture practice website.", "", None, "web", ("plate", "Architecture website")),
}
PLATE_NOTE = {
    "cmaxx": "OWNER: replace this plate with CMAXX desktop and mobile screenshots (no staging-domain URL visible).",
    "lash": "OWNER: replace this plate with Lash Ramush screens, client logo removed and real data replaced with sample data.",
}


KIND = {"web": "Website", "mobile": "Mobile app", "saas": "SaaS product", "brand": "Branding"}


def project_card(key, sizes="(max-width: 899px) 92vw, 30vw"):
    """Project card (homepage, Work page, service pages): media, label, name, scope and,
    when a case page exists, a "Read case study" button. Cards share one height per row."""
    name, label, scope, desc, href, cat, visual = PROJECTS[key]
    if visual[0] == "img":
        _k, iname, widths, ratio, alt = visual
        media = f'<div class="case-visual case-visual--shot">{shot_img(iname, widths, ratio, alt, sizes)}</div>'
    else:
        note = PLATE_NOTE.get(key, f"OWNER: optional screenshots for {plain(name)} can replace this plate.")
        media = (f'<!-- {note} -->\n              <div class="case-visual case-visual--plate" aria-hidden="true"><span>{visual[1]}</span></div>')
    kind = " · ".join(KIND[c] for c in cat.split() if c in KIND)
    if href:
        media = f'<a class="work-card__media" href="{href}" tabindex="-1" aria-hidden="true">{media}</a>'
        title = f'<a href="{href}">{name}</a>'
        cta = f'<a class="btn btn--line work-card__cta" href="{href}">Read case study {NE}<span class="sr-only">: {plain(name)}</span></a>'
    else:
        media = f'<div class="work-card__media">{media}</div>'
        title, cta = name, ""
    more = f'<p class="work-card__desc">{desc}</p>' if desc else ""
    return f'''
          <article class="work-card reveal" data-cat="{cat}">
            {media}
            <div class="work-card__body">
              <p class="work-card__top"><span class="badge">{label}</span><span class="work-card__kind">{kind}</span></p>
              <h3 class="work-card__t">{title}</h3>
              <p class="work-card__scope">{scope}</p>{more}
              {cta}
            </div>
          </article>'''


def work():
    cards = "".join(project_card(k) for k in PROJECTS)
    filters = [("all", "All"), ("web", "Websites"), ("product", "UI/UX"), ("saas", "SaaS &amp; dashboards"), ("mobile", "Mobile"), ("brand", "Branding")]
    return head("Work — Client projects and concepts | AX-Channels",
                "Websites and brands for South African businesses, a fleet logistics app designed for a client, and FINOS, AX-Channels' own product concept.",
                "page", path="work.html", jsonld=ld({"@type": "CollectionPage", "name": "Work — AX-Channels", "url": f"{SITE}/work.html"}, crumbs_ld([("Home", ""), ("Work", "work.html")]))) + tabs("work", False) + f'''
  <main id="main">
    <!-- ============ PAGE HERO ============ -->
    <section class="page-hero" aria-labelledby="work-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Our work</p>
          <h1 class="page-title reveal" id="work-title" data-fit>{esc_lines(["Client work", "and concepts."], 1)}</h1>
          <div class="section-aside reveal">
            <p class="lede">Websites and brands for South African businesses, a fleet logistics app designed for a client, and FINOS, our own product concept. Each project is labelled as client work or a concept.</p>
          </div>
        </div>
        <div class="filters reveal" role="group" aria-label="Filter projects">
          {''.join(f'<button type="button" class="chip" data-filter="{k}" aria-pressed="{str(k == "all").lower()}">{l}</button>' for k, l in filters)}
        </div>
      </div>
    </section>

    <!-- ============ PROJECTS ============ -->
    <section class="section" aria-labelledby="projects-title">
      <div class="container">
        <h2 class="sr-only" id="projects-title">Projects</h2>
        <div class="work-grid work-grid--3" data-work-grid>{cards}
        </div>
        <p class="work-empty" data-work-empty hidden>No projects in this category yet.</p>
      </div>
    </section>

    <!-- ============ WHAT EVERY PROJECT INCLUDES ============ -->
    <section class="section panel paper" aria-labelledby="outcomes-title">
        <div class="container">
          <div class="section-head">
            <p class="eyebrow reveal">What every project includes</p>
            <h2 class="section-title reveal" id="outcomes-title" data-fit>{esc_lines(["Clear scope.", "Real deliverables."], 1)}</h2>
            <div class="section-aside reveal"><p class="lede">A structured process and deliverables your team can actually implement.</p></div>
          </div>
          <ul class="includes reveal" aria-label="Included in every project">
            <li><h3>A structured process</h3><p>Discovery, strategy, design, build and refinement, in that order.</p></li>
            <li><h3>UX in every decision</h3><p>Usability, clarity and function come before decoration.</p></li>
            <li><h3>Developer-ready handoff</h3><p>Design systems and files your developers can build from.</p></li>
            <li><h3>Remote, nationwide</h3><p>Clear communication wherever you are in South Africa.</p></li>
          </ul>
        </div>
    </section>
''' + about_reviews() + contact() + foot(False)


# ================================================================ CASE STUDIES (placeholders)
def case_slug(name):
    return name.lower().replace("&amp;", "and").replace(" ", "-")


def relocate(html, prefix="../"):
    """Prefix site-relative URLs for a page one folder down (work/…)."""
    import re
    keep = ("http:", "https:", "mailto:", "tel:", "#", "data:", "/", "../")

    def fix(url):
        return url if url.startswith(keep) or not url else prefix + url

    html = re.sub(r'\b(href|src|poster)="([^"]*)"', lambda m: f'{m.group(1)}="{fix(m.group(2))}"', html)
    html = re.sub(r'\b(srcset|imagesrcset)="([^"]*)"', lambda m: m.group(1) + '="' + ", ".join(
        fix(part.strip()) for part in m.group(2).split(",")) + '"', html)
    return html


def case_page(name, year, summary):
    slug = case_slug(name)
    path = f"work/{slug}.html"
    jsonld = ld(crumbs_ld([("Home", ""), ("Work", "work.html"), (plain(name), path)]))
    html = head(f"{name} — Case study | AX-Channels", f"{plain(summary)}", "page", path=path, jsonld=jsonld,
                robots="noindex, nofollow") + tabs("work", False) + f'''
  <main id="main">
    <!-- ============ CASE STUDY (placeholder) ============ -->
    <section class="page-hero" aria-labelledby="case-title">
      <div class="container">
        <nav class="crumbs reveal" aria-label="Breadcrumb" style="margin-bottom: 24px">
          <ol><li><a href="index.html">Home</a></li> <li><a href="work.html">Work</a></li> <li aria-current="page">{name}</li></ol>
        </nav>
        <div class="section-head" style="margin-bottom: 0">
          <p class="eyebrow reveal">Case study · {year}</p>
          <h1 class="page-title reveal" id="case-title" data-fit>{esc_lines([name])}</h1>
          <div class="section-aside reveal">
            <p class="lede">{summary}</p>
            <a class="btn btn--line" href="work.html">Back to work {NE}</a>
          </div>
        </div>
      </div>
    </section>

    <!-- Unconfirmed placeholder project: unlinked and noindex. Owner to decide whether to delete this page. -->
''' + contact() + foot(False)
    return path, relocate(html)


def testimonials(service=None, limit=6):
    """Testimonial section, or nothing while tools/testimonials.py has no real reviews."""
    from testimonials import TESTIMONIALS
    items = TESTIMONIALS
    if service:
        tagged = [t for t in items if service in t.get("services", [])]
        general = [t for t in items if not t.get("services")]
        items = tagged or general or items
    items = items[:limit]
    if not items:
        return ""
    return testimonials_section(items, service is None)


def detail(t):
    return f"<span>{t['detail']}</span>" if t.get("detail") else ""


def reviews_block(items):
    """Client reviews: a spotlight quote with a reviewer list. With JS and motion it auto-advances
    (pausable); without JS every review is shown in full."""
    stars = f'<span class="stars stars--rate" aria-hidden="true">{STAR * 5}</span>'
    panels = "".join(f'''
            <div class="rv__item" id="rv-{n}" role="tabpanel" aria-labelledby="rv-tab-{n}" data-rv-item><figure>
              <span class="rv__meta">{stars}<span class="label">Google review<span class="sr-only">, rated 5 out of 5</span></span></span>
              <blockquote class="rv__q"><p>{t["quote"]}</p></blockquote>
              <figcaption class="rv__by"><strong>{t["name"]}</strong>{detail(t)}</figcaption>
            </figure></div>''' for n, t in enumerate(items))
    tabs_ = "".join(f'''
            <button class="rv__tab" type="button" role="tab" id="rv-tab-{n}" aria-controls="rv-{n}" aria-selected="{str(n == 0).lower()}" tabindex="{0 if n == 0 else -1}" data-rv-tab>
              <span class="rv__no">{n + 1:02d}</span>
              <span class="rv__who"><strong>{t.get("company", t["name"])}</strong><span>{t["name"]}</span></span>
              <span class="rv__bar" aria-hidden="true"><i></i></span>
            </button>''' for n, t in enumerate(items))
    nav = (f'''
          <div class="rv__side">
            <div class="rv__tabs" role="tablist" aria-label="Client reviews">{tabs_}
            </div>
            <button class="rv__pause" type="button" data-rv-pause hidden>Pause</button>
          </div>''' if len(items) > 1 else "")
    return f'''
        <div class="rv reveal{' rv--solo' if len(items) == 1 else ''}" data-reviews>
          <div class="rv__stage">{panels}
          </div>{nav}
        </div>'''


def testimonials_section(items, home=False):
    """Client experiences section: the same heading and reviews spotlight on every page."""
    title = '<h2 class="home-t reveal" id="reviews-title">What clients say <i>about working with us.</i></h2>'
    return f'''
    <!-- ============ CLIENT EXPERIENCES ============ -->
    <section class="section" id="reviews" aria-labelledby="reviews-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Client experiences</p>
          {title}
          <div class="section-aside reveal">
            <p class="lede">Feedback from businesses we have designed websites and brands for, as posted on our Google Business Profile, where we are rated {GOOGLE_RATING} out of 5 from {GOOGLE_COUNT} reviews.</p>
            <a class="btn btn--line" {REVIEWS_LINK}>Read our Google reviews {NE}<span class="sr-only"> (opens in a new tab)</span></a>
          </div>
        </div>{reviews_block(items)}
      </div>
    </section>
'''


def lastmod(path):
    """Date a page last changed: today if it differs from the last commit, else that commit's date."""
    import subprocess
    from datetime import date
    f = path or "index.html"
    run = lambda *a: subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True)
    if run("diff", "--quiet", "HEAD", "--", f).returncode != 0 or not run("ls-files", "--error-unmatch", f).stdout:
        return date.today().isoformat()
    return run("log", "-1", "--format=%cs", "--", f).stdout.strip() or date.today().isoformat()


def sitemap():
    pages = [("", "1.0"), ("services.html", "0.9"), ("about.html", "0.8"), ("work.html", "0.8"), ("contact.html", "0.8"), ("work/finos.html", "0.8"), ("work/cmaxx.html", "0.8"), ("work/lash-ramush.html", "0.8"), ("privacy.html", "0.3"), ("terms.html", "0.3")] + [(f"{slug}.html", "0.9") for slug, _ in SERVICE_LINKS]
    urls = "".join(f"  <url><loc>{SITE}/{p}</loc><lastmod>{lastmod(p)}</lastmod><priority>{pr}</priority></url>\n" for p, pr in pages)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n'


def not_found():
    """404 page. Served at any depth, so links are made root-relative (the site lives at the domain root)."""
    html = head("Page not found (404) | AX-Channels", "This page has moved or doesn't exist. Find your way back to AX-Channels' websites, services, work and contact details.", "page", path="404.html",
                robots="noindex") + tabs("", False, contact_href="contact.html") + f'''
  <main id="main">
    <section class="page-hero nf" aria-labelledby="nf-title">
      <div class="container">
        <div class="illo-band illo-band--nf">
          {illo("404-frayed", "")}
        </div>
        <div class="section-head">
          <p class="eyebrow reveal">Error 404</p>
          <h1 class="page-title reveal" id="nf-title">Page not found.</h1>
          <div class="section-aside reveal">
            <p class="lede">This page has moved or doesn't exist.</p>
            <div class="btn-row">
              <a href="index.html" class="btn">Go to the home page {NE}</a>
              <a href="work.html" class="btn btn--line">See our work {NE}</a>
            </div>
          </div>
        </div>
      </div>
    </section>
  </main>
''' + foot(False, contact_href="contact.html")
    return relocate(html, "/")


def write(fname, html):
    (ROOT / fname).write_text(html)
    print("wrote", fname)


PROTO_HEAD = ('<meta name="robots" content="noindex, follow">\n'
              '  <meta name="description" content="The FINOS interactive prototype by AX-Channels: a clickable fintech product concept. Any details will do on the demo sign-in.">\n'
              '  <link rel="icon" href="../favicon.ico" sizes="48x48">\n  <link rel="icon" href="../favicon.svg" type="image/svg+xml">\n'
              '  <link rel="apple-touch-icon" href="../apple-touch-icon.png">\n  ')


def tag_prototype():
    """The uploaded FINOS prototype is published as given; only its head gets a real title,
    noindex (it is a demo, not a page to rank) and the site icons. Idempotent."""
    f = ROOT / "work/finos-prototype.html"
    if not f.exists():
        return
    s = f.read_text(encoding="utf-8")
    head, sep, rest = s.partition("</head>")
    if 'name="robots"' not in head:
        head = head.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n  ' + PROTO_HEAD.rstrip(), 1)
    head = head.replace("<title>Bundled Page</title>", "<title>FINOS interactive prototype | AX-Channels</title>", 1)
    if not head.lstrip().lower().startswith("<!doctype html>\n<html lang"):
        head = head.replace("<html>", '<html lang="en">', 1)
    f.write_text(head + sep + rest, encoding="utf-8")


if __name__ == "__main__":
    tag_prototype()
    for fname, fn in (("index.html", home), ("about.html", about), ("work.html", work), ("contact.html", contact_page),
                      ("404.html", not_found)):
        write(fname, fn())
    import service_pages  # noqa: E402  (imports this module's shared parts)
    write("services.html", service_pages.overview(sys.modules[__name__]))
    for slug, html in service_pages.build(sys.modules[__name__]):
        write(f"{slug}.html", html)
    (ROOT / "work").mkdir(exist_ok=True)
    for name, year, _tags, summary, *_rest in LEGACY_CASES:
        path, html = case_page(name, year, summary)
        write(path, html)
    import finos_case  # noqa: E402
    path, html = finos_case.page(sys.modules[__name__])
    write(path, html)
    import client_cases  # noqa: E402
    for path, html in client_cases.build(sys.modules[__name__]):
        write(path, html)
    import legal_pages  # noqa: E402
    for path, html in legal_pages.build(sys.modules[__name__]):
        write(path, html)
    write("sitemap.xml", sitemap())
