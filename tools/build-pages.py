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
V = "20261211"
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
    "@type": ["LocalBusiness", "ProfessionalService"],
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
  <script>document.documentElement.classList.add('js');if (!matchMedia('(prefers-reduced-motion: reduce)').matches) document.documentElement.classList.add('motion');</script>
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
            <li><a href="contact.html" data-cta="footer-contact">Contact</a></li>
          </ul>
        </nav>
        <nav aria-label="Services">
          <p class="eyebrow">Services</p>
          <ul>{''.join(f'<li><a href="{slug}.html">{name}</a></li>' for slug, name in FOOT_SERVICES)}</ul>
        </nav>
        <div>
          <p class="eyebrow">Contact</p>
          <ul>
            <li><a href="mailto:hello@axchannels.co.za" data-cta="footer-email">hello@axchannels.co.za</a></li>
            <li><a href="{WA}" target="_blank" rel="noopener" data-cta="footer-whatsapp">{PHONE_TEXT}<span class="sr-only"> (WhatsApp, opens in a new tab)</span></a></li>
            <li class="foot__fact">Johannesburg and Ermelo, South Africa</li>
          </ul>
        </div>
        <nav aria-label="Documents">
          <p class="eyebrow">Documents</p>
          <ul>
            <li><a class="foot__doc" href="assets/docs/ax-channels-company-profile.pdf" target="_blank" rel="noopener" data-cta="footer-company-profile">Company profile<span class="foot__meta">PDF, 380 KB</span><span class="sr-only"> (opens in a new tab)</span></a></li>
          </ul>
        </nav>{social}
      </div>
      <div class="strip strip--foot">
        <span>© <span data-year>2026</span> AX-Channels. All rights reserved.</span>
        <span class="foot__legal"><a href="privacy.html">Privacy Policy</a> · <a href="terms.html">Terms of Service</a>{' · <button class="foot__cookie" type="button" data-consent-open>Cookie settings</button>' if GA4_ID else ''}</span>
        <a href="#main">Back to top <span class="glyph">{svg('<path d="M8 13V3M4 7l4-4 4 4"/>', "", 10)}</span></a>
      </div>
    </div>

    <a class="btn wa-fab" href="{WA}" target="_blank" rel="noopener" data-cta="fab-whatsapp" aria-label="WhatsApp us: chat with AX-Channels on 060 102 0774 (opens in a new tab)">{I_WA}<span class="txt">WhatsApp us</span> {NE}</a>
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
# The home page has three jobs, in order: convert, build trust, answer client questions.
# Every section does one of them (DESIGN.md §7, Home). Longer copy lives on the inner pages:
# the approach on About, the five-step process on Services, the full portfolio on Work.

# Kept for the About page ("What you can expect").
HOME_EXPECT = [
    ("Business understanding", "We consider your objectives and requirements before deciding what to create."),
    ("A collaborative process", "You're involved in important decisions, with opportunities to review the work and provide feedback."),
    ("Clear communication", "We keep you informed about progress, decisions and what happens next."),
]

# The five steps, shown in full on the Services page and the Contact page.
HOME_PROCESS = [
    ("Discover", "We learn about your business, goals, customers and requirements."),
    ("Define", "We agree the scope, approach, deliverables, timeline and cost before work begins."),
    ("Design", "We develop the structure, user experience and visual direction, with review points for your feedback."),
    ("Build or hand off", "Websites are developed and tested. App and product designs are handed to your developers with prototypes and documentation."),
    ("Deliver and support", "We hand over the agreed deliverables and explain what you have. Ongoing support can be arranged."),
]
FORM_SERVICES = ["Website Design &amp; Development", "UI/UX &amp; Product Design", "Mobile App Design",
                 "SaaS &amp; Enterprise Systems", "Branding &amp; Digital Identity", "Not sure yet"]

# Owner-supplied figures (5 Dec 2026) that used to sit in a "Latest achievements" band on the home
# and About pages. Not published: each belongs only inside the case study it comes from, with its
# context, and none of the current case studies is the source. [CONFIRM source] before placing them.
# The household-survey figure is personal research, not studio work: never publish it on this site.
UNPLACED_METRICS = [
    "25% reduction in customer support tickets",
    "50% increase in task success",
    "60% less design-to-development friction",
]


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


def enquiry_form(cta="contact"):
    """WhatsApp enquiry form (assets/js/main.js builds the message and opens wa.me).
    Required fields first; the business name is optional and last."""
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
              <label for="f-svc">What do you need?</label>
              <select id="f-svc" name="service">{opts}</select>
            </div>
            <div class="field field--wide">
              <label for="f-msg">Tell us about your project <span class="field__req">(required)</span></label>
              <textarea id="f-msg" name="project" rows="5" required minlength="20" maxlength="1500" data-min="20"
                        data-msg-empty="Please tell us a little about your project." data-msg-short="Please add a little more detail (at least 20 characters), such as what you need and by when."
                        data-msg-links="Please keep links to two or fewer; you can share more in WhatsApp." aria-describedby="f-msg-err f-msg-hint"></textarea>
              <p class="field__hint" id="f-msg-hint">What you need, who it's for and any timing. 20 to 1,500 characters.</p>
              <p class="field__err" id="f-msg-err" hidden></p>
            </div>
            <div class="field field--wide">
              <label for="f-biz">Business name <span class="field__opt">(optional)</span></label>
              <input id="f-biz" name="business" type="text" autocomplete="organization" maxlength="120">
            </div>
            <div class="field field--trap" aria-hidden="true">
              <label for="f-website">Leave this field empty</label>
              <input id="f-website" name="website" type="text" tabindex="-1" autocomplete="off">
            </div>
            <div class="field field--wide enquiry__foot">
              <p class="sr-only" role="status" data-form-status></p>
              <button class="btn" type="submit" data-cta="{cta}-form-submit">Continue in WhatsApp {NE}<span class="sr-only"> (opens in a new tab)</span></button>
              <p class="enquiry__help">This opens WhatsApp with your details filled in. Your message is sent when you press send in WhatsApp.</p>
            </div>
          </form>'''


def hero_rating():
    """The Google rating in the hero index row (service pages)."""
    return (f'<a class="hx__rate" {REVIEWS_LINK}><span class="hx__score">{GOOGLE_RATING}</span>'
            f'<span class="hx__rate-m"><span class="stars stars--rate" aria-hidden="true">{STAR * 5}</span>'
            f'<span>Rated {GOOGLE_RATING} out of 5 from {GOOGLE_COUNT} Google reviews{REVIEWS_SR}</span></span></a>')


HERO_NOTE = "We reply within 24 working hours. Based in Johannesburg and Ermelo, working with businesses across South Africa."

# ---------------------------------------------------------------- home: sections
START = "Start a project"                       # the one label for every primary CTA on the home page
START_WA = wa_msg("Hi AX-Channels, I'd like to start a project.")


def start_btn(where, cls="btn"):
    return (f'<a class="{cls}" href="{START_WA}" target="_blank" rel="noopener" data-cta="{where}-start-project">'
            f'{START} {NE}<span class="sr-only"> (opens WhatsApp in a new tab)</span></a>')


def channels_svg(cls, n=9, gap=7, w=600, h=120, y0=24, rise=48, dot=True, track=4):
    """The "channel" brand pattern: parallel carriers that run, then turn, with one dot travelling a
    carrier (CSS offset-path; still under reduced motion). Decorative."""
    paths = []
    for i in range(n):
        y = y0 + i * gap
        d = f"M-10 {y} C {w * .38:.0f} {y}, {w * .5:.0f} {y + rise}, {w * .78:.0f} {y + rise} S {w + 20} {y + rise}, {w + 40} {y + rise}"
        paths.append(f'<path d="{d}" stroke-opacity="{0.2 + 0.8 * (1 - i / n):.2f}"/>')
    ty = y0 + track * gap
    mover = (f'<circle class="hp-mover" r="3.5" style="offset-path: path(\'M-10 {ty} C {w * .38:.0f} {ty}, {w * .5:.0f} {ty + rise}, '
             f'{w * .78:.0f} {ty + rise} S {w + 20} {ty + rise}, {w + 40} {ty + rise}\')"/>') if dot else ""
    return (f'<svg class="hp-chan {cls}" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">'
            f'<g fill="none" stroke="currentColor" stroke-width="1" vector-effect="non-scaling-stroke">{"".join(paths)}</g>{mover}</svg>')


# Abstract case art (the company profile's drawings): brand line work that hints at each project.
# No screenshots, no device mockups, no client logos, no figures.
CASE_ART = {
    "cmaxx": ('<svg viewBox="0 0 320 180" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false"><g fill="none" stroke="currentColor" stroke-linecap="round">'
              + "".join(f'<path d="M160 136 m-{18 + i * 18} 0 a {18 + i * 18} {18 + i * 18} 0 0 1 {2 * (18 + i * 18)} 0" stroke-opacity="{1 - i * .14:.2f}"/>' for i in range(6))
              + '</g><circle cx="160" cy="136" r="4" fill="currentColor"/><g fill="none" stroke="currentColor" stroke-opacity=".35"><rect x="20" y="20" width="92" height="56" rx="3"/><path d="M20 30h92M28 42h40M28 50h56M28 58h30"/></g></svg>'),
    "lash": ('<svg viewBox="0 0 320 180" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">'
             '<path d="M-10 140 C 60 140, 80 70, 150 70 S 240 120, 330 50" fill="none" stroke="currentColor" stroke-opacity=".9" stroke-width="1.2" stroke-dasharray="2 5"/>'
             '<g fill="currentColor"><circle cx="22" cy="138" r="4"/><circle cx="300" cy="62" r="4"/></g>'
             '<circle class="hp-mover" r="5" fill="currentColor" style="offset-path: path(\'M-10 140 C 60 140, 80 70, 150 70 S 240 120, 330 50\')"/>'
             '<g fill="none" stroke="currentColor" stroke-opacity=".45"><rect x="212" y="84" width="62" height="80" rx="9"/><path d="M222 100h30M222 108h42M222 120h42M222 128h28"/></g></svg>'),
    "finos": ('<svg viewBox="0 0 320 180" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false"><g fill="none" stroke="currentColor" stroke-opacity=".35">'
              '<rect x="18" y="22" width="284" height="136" rx="5"/><path d="M78 22v136M28 38h36M28 50h28M28 62h32M28 74h24"/>'
              '<rect x="90" y="34" width="62" height="30" rx="2"/><rect x="162" y="34" width="62" height="30" rx="2"/><rect x="234" y="34" width="56" height="30" rx="2"/></g>'
              '<path d="M92 140 L120 124 L146 130 L176 104 L204 110 L232 86 L262 94 L290 72" fill="none" stroke="currentColor" stroke-width="1.4"/>'
              '<circle cx="232" cy="86" r="3" fill="currentColor"/></svg>'),
}

# (key, name, type tag, one-line summary from the case study, link). No metrics: none of the case
# studies has a published outcome figure yet.
HOME_WORK = [
    ("cmaxx", "CMAXX WiFi Solutions", "Client project · Corporate website",
     "A corporate website presenting connectivity, infrastructure and technology services.", "work/cmaxx.html"),
    ("lash", "Lash Ramush Investment", "Client project · Mobile app UX/UI",
     "A mobile app designed for fleet logistics, delivered as an interactive prototype for development.", "work/lash-ramush.html"),
    ("finos", "FINOS", "Studio concept · SaaS product",
     "Our own fintech product concept: a financial command centre with dashboards, decision modelling and a 27-screen prototype.", "work/finos.html"),
]

# Service visuals: small line drawings that hint at each service (the company profile's set).
_S = 'fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"'
SERVICE_VIZ = {
    "website-design-development": f'<svg viewBox="0 0 200 130" aria-hidden="true" focusable="false"><g {_S}><rect x="22" y="16" width="156" height="100" rx="5"/><path d="M22 28h156"/><circle cx="30" cy="22" r="1.6"/><circle cx="36" cy="22" r="1.6"/><circle cx="42" cy="22" r="1.6"/><path d="M34 38h18M120 38h10M136 38h10M152 38h14"/><path d="M34 56h74M34 64h58" stroke-width="3.2"/><path d="M34 74h64"/><rect x="34" y="82" width="26" height="8" rx="4" fill="currentColor"/><rect x="118" y="50" width="48" height="40" rx="3"/><path d="M118 80l14-12 10 8 10-10 14 12"/></g></svg>',
    "ui-ux-design": f'<svg viewBox="0 0 200 130" aria-hidden="true" focusable="false"><g {_S}><rect x="18" y="26" width="44" height="78" rx="4"/><rect x="78" y="26" width="44" height="78" rx="4"/><rect x="138" y="26" width="44" height="78" rx="4"/><path d="M62 65h16M74 61l4 4-4 4M122 65h16M134 61l4 4-4 4"/><path d="M26 38h20M26 46h28M26 56h28v14H26zM26 80h28M26 88h16"/><path d="M86 38h22M86 48h28v28H86z" opacity=".55"/><path d="M86 84h28M86 92h18"/><circle cx="160" cy="50" r="9"/><path d="M155 50l4 4 6-7M146 70h28M150 78h20"/><rect x="146" y="88" width="28" height="8" rx="4" fill="currentColor"/></g></svg>',
    "mobile-app-design": f'<svg viewBox="0 0 200 130" aria-hidden="true" focusable="false"><g {_S}><rect x="74" y="8" width="52" height="114" rx="9"/><path d="M93 14h14M82 26h22M82 32h14"/><rect x="82" y="40" width="36" height="22" rx="3"/><path d="M82 72h36M82 82h36M82 92h36" opacity=".55"/><path d="M78 108h44"/></g><g {_S} opacity=".45"><rect x="24" y="34" width="38" height="70" rx="7"/><rect x="138" y="34" width="38" height="70" rx="7"/><path d="M30 46h20M30 56h26M144 46h20M144 56h26"/></g></svg>',
    "saas-dashboard-design": f'<svg viewBox="0 0 200 130" aria-hidden="true" focusable="false"><g {_S}><rect x="14" y="14" width="172" height="102" rx="5"/><path d="M50 14v102"/><path d="M22 26h20M22 38h16M22 48h20M22 58h14" opacity=".6"/><rect x="58" y="22" width="36" height="20" rx="2"/><rect x="100" y="22" width="36" height="20" rx="2"/><rect x="142" y="22" width="36" height="20" rx="2"/><rect x="58" y="50" width="78" height="58" rx="2"/><path d="M66 96l14-14 12 8 14-20 14 10 10-12"/><rect x="142" y="50" width="36" height="58" rx="2"/></g><g fill="currentColor"><rect x="148" y="90" width="5" height="12"/><rect x="156" y="80" width="5" height="22"/><rect x="164" y="72" width="5" height="30"/></g></svg>',
    "branding-graphic-design": f'<svg viewBox="0 0 200 130" aria-hidden="true" focusable="false"><g {_S}><rect x="18" y="18" width="80" height="94" rx="3"/><circle cx="58" cy="54" r="18"/><path d="M36 86h44M42 94h32"/><rect x="110" y="18" width="72" height="44" rx="3"/><path d="M118 30h30M118 38h44M118 46h24" opacity=".6"/></g><rect x="110" y="70" width="20" height="20" rx="2" fill="currentColor"/><rect x="136" y="70" width="20" height="20" rx="2" fill="currentColor" opacity=".55"/><rect x="162" y="70" width="20" height="20" rx="2" fill="currentColor" opacity=".2"/></svg>',
}

# (slug, name, one line: who it's for and the result). Lines from the company profile.
HOME_SERVICES = [
    ("website-design-development", "Website Design &amp; Development",
     "Business websites that explain what you do and turn visitors into enquiries, designed, built and tested by us."),
    ("ui-ux-design", "UI/UX &amp; Product Design",
     "Clear, usable interfaces for products and internal tools, from research through to a developer-ready handoff."),
    ("mobile-app-design", "Mobile App Design",
     "App structure, journeys and interface design for iOS and Android, delivered as an interactive prototype."),
    ("saas-dashboard-design", "SaaS &amp; Enterprise Systems",
     "Interfaces for software products and the systems businesses run on, built to make complex work faster and clearer."),
    ("branding-graphic-design", "Branding &amp; Digital Identity",
     "A consistent identity across every place your business shows up, online and in print."),
]

HOME_STEPS = [
    ("Tell us about your project", "Send a WhatsApp or use the form. We reply within 24 working hours."),
    ("Get a clear quote", "Scope, price and timeline are agreed before any work starts."),
    ("We design, build and support", "You review the work at each stage, and support after launch can be arranged."),
]


def confirm(text):
    """A visible placeholder for a fact the owner still has to supply."""
    return f'<mark class="confirm">[CONFIRM: {text}]</mark>'


HOME_FAQ = [
    ("How much does a website cost?",
     "Website packages start at R2,999 for a Starter Website, R5,999 for a Business Website and from R8,999 for an Advanced Website. "
     "We confirm a final quote after a short chat about what you need."),
    ("How long does a project take?",
     "We agree the timeline with you before any work starts. " + confirm("typical timelines per service, for example a Starter Website, a Business Website and a mobile app design")),
    ("What do I need to get started?",
     "A short description of your business and what you need, sent on WhatsApp or through the form below. "
     + confirm("what clients should have ready, such as a logo, text, photos or a domain name")),
    ("How does payment work?",
     confirm("deposit and milestone payment terms")),
    ("Do you handle domain, hosting and updates?",
     confirm("whether domain registration, hosting and ongoing updates are included or arranged separately")
     + " Support after launch can be arranged."),
    ("Do I own the final website and design files?",
     "Ownership of the work is set out in your project agreement. " + confirm("whether clients own the final website and design files once the project is paid in full")),
]


def plain_text(html):
    import re
    return re.sub(r"<[^>]+>", "", html).replace("&amp;", "&").replace("&nbsp;", " ")


def home_header():
    """Home page header: logo, four plain links (no dropdown) and the one primary button.
    Under 900px the links fold behind a Menu button (main.js); without JS they stay visible."""
    links = [("Work", "#work", "work"), ("Services", "#services", "services"), ("About", "about.html", "about"), ("Contact", "#contact", "contact")]
    items = "".join(f'<li><a class="tab" href="{h}" data-key="{k}" data-cta="nav-{k}">{l}</a></li>' for l, h, k in links)
    return f'''
  <header class="site-header site-header--home">
    <nav class="tabs tabs--home" aria-label="Primary">
      <a class="tab tab--brand" href="#home" aria-label="AX-Channels home">AX-Channels<sup>®</sup></a>
      <button class="tab tabs__menu" type="button" aria-expanded="false" aria-controls="nav-links" data-menu hidden>Menu</button>
      <ul class="tabs__links" id="nav-links">{items}</ul>
    </nav>
    {start_btn("header", "btn tabs-cta")}
  </header>
'''


def home():
    from testimonials import TESTIMONIALS
    title = "Web Design Johannesburg &amp; Ermelo | AX-Channels Studio"
    desc = ("Web design in Johannesburg and Ermelo. AX-Channels builds websites from R2,999 and designs apps, "
            "dashboards and brands, with scope and cost agreed upfront.")
    rating = (f'<a class="hp-trust__rate" {REVIEWS_LINK} data-cta="hero-google-reviews"><span class="hp-star" aria-hidden="true">★</span> '
              f'{GOOGLE_RATING} from {GOOGLE_COUNT} Google reviews{REVIEWS_SR}</a>')

    work = "".join(f'''
          <article class="hp-case">
            <a class="hp-case__art" href="{href}" tabindex="-1" aria-hidden="true">{CASE_ART[k]}</a>
            <p class="hp-tag">{tag}</p>
            <h3 class="hp-case__t"><a href="{href}">{name}</a></h3>
            <p class="hp-case__p">{line}</p>
            <a class="hp-link" href="{href}" data-cta="work-{k}">Read case study {NE}<span class="sr-only">: {plain_text(name)}</span></a>
          </article>''' for k, name, tag, line, href in HOME_WORK)

    import service_pages
    services = "".join(f'''
          <li class="hp-svc">
            <div class="hp-svc__viz">{SERVICE_VIZ[slug]}</div>
            <h3 class="hp-svc__t">{name}</h3>
            <p class="hp-svc__p">{line}</p>
            <p class="hp-svc__price">{service_pages.starting_price(slug)}</p>
            <a class="hp-link" href="{slug}.html" data-cta="service-{slug}">View service {NE}<span class="sr-only">: {plain_text(name)}</span></a>
          </li>''' for slug, name, line in HOME_SERVICES)

    steps = "".join(f'''
          <li class="hp-step"><span class="hp-step__no">{i + 1}</span><h3 class="hp-step__t">{t}</h3><p>{d}</p></li>'''
                    for i, (t, d) in enumerate(HOME_STEPS))

    reviews = "".join(f'''
          <figure class="hp-review">
            <span class="hp-review__stars" aria-hidden="true">★★★★★</span><span class="sr-only">Rated 5 out of 5.</span>
            <blockquote><p>{t["quote"]}</p></blockquote>
            <figcaption><strong>{t["name"]}</strong>{f'<span>{t["detail"]}</span>' if t.get("detail") else '<span>Google review</span>'}</figcaption>
          </figure>''' for t in TESTIMONIALS[:3])

    faq = "".join(f'''
          <details class="hp-faq__row">
            <summary><span class="hp-faq__q">{q}</span><span class="hp-faq__pm" aria-hidden="true"></span></summary>
            <p class="hp-faq__a">{a}</p>
          </details>''' for q, a in HOME_FAQ)

    jsonld = ld(
        ORG,
        {"@type": "WebSite", "name": "AX-Channels", "url": f"{SITE}/"},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": plain_text(q), "acceptedAnswer": {"@type": "Answer", "text": plain_text(a)}} for q, a in HOME_FAQ]},
    )
    return head(title, desc, "home home--simple", "", "", jsonld=jsonld) + home_header() + f'''
  <main id="main">
    <!-- ============ 1 HERO: what we do, for whom, why trust us ============ -->
    <section class="hx hp-hero" id="home" aria-labelledby="hero-title">
      <div class="hx__field hx__field--dots" data-dots aria-hidden="true">{img("contact-dots", [900, 1600], 1600, 1598, "", "(max-width: 899px) 120vw, 60vw", 'fetchpriority="low"')}</div>
      <div class="hp-wrap">
        <p class="eyebrow hp-hero__eyebrow">Digital design studio · Johannesburg &amp; Ermelo</p>
        <h1 class="hp-hero__t" id="hero-title">We build websites and digital products for South African businesses.</h1>
        <p class="hp-hero__p">Business websites, app and product design, and branding, with the scope and cost agreed with you before any work starts.</p>
        <div class="hp-hero__act">
          {start_btn("hero")}
          <a class="hp-link hp-link--lg" href="#work" data-cta="hero-see-work">See our work {DOWN}</a>
        </div>
        <p class="hp-trust">{rating}<span class="hp-trust__sep" aria-hidden="true">·</span><span>Reply within 24 working hours</span><span class="hp-trust__sep" aria-hidden="true">·</span><span>Johannesburg &amp; Ermelo</span></p>
      </div>
    </section>

    <!-- ============ 2 SELECTED WORK: proof ============ -->
    <section class="hp-sec hp-sec--paper paper" id="work" aria-labelledby="work-title">
      <div class="hp-wrap">
        <div class="hp-head">
          <p class="eyebrow">Selected work</p>
          <h2 class="hp-h2" id="work-title">Work for real businesses.</h2>
        </div>
        <div class="hp-cases">{work}
        </div>
        <p class="hp-more"><a class="hp-link" href="work.html" data-cta="work-see-all">See all work {NE}</a></p>
      </div>
    </section>

    <!-- ============ 3 SERVICES & STARTING PRICES: what it costs ============ -->
    <section class="hp-sec" id="services" aria-labelledby="services-title">
      <div class="hp-wrap">
        <div class="hp-head">
          <p class="eyebrow">Services and starting prices</p>
          <h2 class="hp-h2" id="services-title">Five services, one studio.</h2>
        </div>
        <ul class="hp-svcs">{services}
        </ul>
        <p class="hp-note">Not sure what you need? Tell us about your business and we'll recommend a starting point. <a class="hp-link" href="#contact" data-cta="services-start-project">{START} {NE}</a></p>
      </div>
    </section>

    <!-- ============ 4 HOW IT WORKS: what happens after I contact you ============ -->
    <section class="hp-sec hp-sec--rule" id="how" aria-labelledby="how-title">
      <div class="hp-wrap">
        <div class="hp-head">
          <p class="eyebrow">How it works</p>
          <h2 class="hp-h2" id="how-title">Three steps, no surprises.</h2>
        </div>
        <div class="hp-steps-wrap">
          {channels_svg("hp-chan--steps", w=1200, h=96, y0=16, rise=32)}
          <ol class="hp-steps">{steps}
          </ol>
        </div>
        <p class="hp-more"><a class="hp-link" href="services.html#process" data-cta="how-full-process">See the full five-step process {NE}</a></p>
      </div>
    </section>

    <!-- ============ 5 REVIEWS: trust ============ -->
    <section class="hp-sec hp-sec--paper paper" id="reviews" aria-labelledby="reviews-title">
      <div class="hp-wrap">
        <div class="hp-head hp-head--split">
          <div>
            <p class="eyebrow">Client reviews</p>
            <h2 class="hp-h2" id="reviews-title">Rated by the people we work for.</h2>
          </div>
          <div class="hp-score">
            <p class="hp-score__n">{GOOGLE_RATING}</p>
            <p class="hp-score__m"><span class="hp-review__stars" aria-hidden="true">★★★★★</span><span>{GOOGLE_COUNT} Google reviews</span></p>
            <a class="hp-link" {REVIEWS_LINK} data-cta="reviews-google">Read all Google reviews {NE}<span class="sr-only"> (opens in a new tab)</span></a>
          </div>
        </div>
        <div class="hp-reviews">{reviews}
        </div>
      </div>
    </section>

    <!-- ============ 6 FAQ: objections, answered ============ -->
    <section class="hp-sec" id="faq" aria-labelledby="faq-title">
      <div class="hp-wrap hp-faq">
        <div class="hp-head">
          <p class="eyebrow">Questions</p>
          <h2 class="hp-h2" id="faq-title">Before you get in touch.</h2>
        </div>
        <div class="hp-faq__list">{faq}
        </div>
      </div>
    </section>

    <!-- ============ 7 CONTACT: convert ============ -->
    <section class="hp-sec hp-sec--contact" id="contact" aria-labelledby="contact-title">
      <div class="hp-wrap hp-contact">
        <div class="hp-contact__intro">
          <p class="eyebrow">Start a project</p>
          <h2 class="hp-h2" id="contact-title">Let's talk about your project.</h2>
          <p class="hp-contact__p">We reply within 24 working hours.</p>
          {channels_svg("hp-chan--contact", n=8, gap=6, w=400, h=110, y0=20, rise=40)}
        </div>
        <div class="hp-contact__form">{enquiry_form("contact")}
          <p class="hp-contact__alt">Prefer email? <a href="mailto:{EMAIL}" data-cta="contact-email">{EMAIL}</a><br>
            Call or WhatsApp: <a href="tel:{PHONE_CALL}" data-cta="contact-phone">{PHONE_TEXT}</a></p>
        </div>
      </div>
    </section>
''' + foot(True)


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

    <!-- ============ APPROACH (moved from the home page) ============ -->
    <section class="section panel paper" id="approach" aria-labelledby="approach-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Our approach</p>
          <h2 class="section-title reveal" id="approach-title" data-fit>{esc_lines(["Good digital work", "starts with understanding."], 1)}</h2>
          <div class="section-aside reveal">
            <p class="lede">Your business has its own goals, customers and ways of working. The right digital solution should take all of that into account.</p>
            <p>Before recommending a direction, we take time to understand what you're trying to achieve, where the challenges are and what your customers need.</p>
            <p>That understanding shapes how we approach the work, from the structure of a business website to the experience of a mobile app or the interface of a complex business system.</p>
          </div>
        </div>
        <p class="eyebrow reveal" id="expect-title">What you can expect</p>
        <ul class="why why--3" aria-labelledby="expect-title">{''.join(f'<li class="why__item reveal" style="--d: {i}"><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(HOME_EXPECT))}</ul>
      </div>
    </section>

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
