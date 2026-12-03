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
V = "20261213"
SITE = "https://axchannels.co.za"  # production origin for canonical URLs, sitemap and structured data
PHONE_CALL = "+27601020774"
PHONE_WA = "+27609381313"
EMAIL = "hello@axchannels.co.za"

# Google Business Profile: "AX-Channels - Web design Ermelo"
GOOGLE_REVIEWS = ("https://www.google.com/maps/place/AX-Channels+-+Web+design+Ermelo/@-26.3910875,28.9882144,15z/"
                  "data=!4m8!3m7!1s0x2bd807df35fbe25:0x9ce1c1142f0bbca2!8m2!3d-26.3910875!4d28.9882144!9m1!1b1!16s%2Fg%2F11w4tw10qs")
GOOGLE_MAPS = "https://maps.google.com/?cid=11304528832109460642"  # permanent link to the listing
RATING, REVIEW_COUNT = "5.0", 16  # as shown on the profile; update here when it changes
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
    "website-design-development": ("Corporate sites, landing pages, e-commerce and CMS websites.", "service-web"),
    "ui-ux-design": ("User flows, wireframes, prototypes and design systems.", "service-ux"),
    "saas-dashboard-design": ("Admin, operational and role-based dashboards.", "service-saas"),
    "mobile-app-design": ("iOS and Android app UI/UX, flows and prototypes.", "service-mobile"),
    "branding-graphic-design": ("Logos, identity systems, guidelines and graphics.", "service-brand"),
}


def wa_link(topic=None):
    """WhatsApp link with a pre-filled message, optionally about one service."""
    from urllib.parse import quote
    msg = f"Hi AX-Channels, I'd like to talk about {topic}." if topic else "Hi AX-Channels, I'd like to talk about a project."
    return "https://wa.me/27609381313?text=" + quote(msg)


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
    "image": f"{SITE}/assets/img/og.jpg",
    "description": "A South African digital design studio specialising in UX, UI and digital solutions: websites, mobile apps, SaaS and enterprise dashboards, and brand identity.",
    "email": EMAIL,
    "telephone": PHONE_CALL,
    "areaServed": {"@type": "Country", "name": "South Africa"},
    "address": {"@type": "PostalAddress", "addressLocality": "Ermelo", "addressRegion": "Mpumalanga", "addressCountry": "ZA"},
    "geo": {"@type": "GeoCoordinates", "latitude": -26.3910875, "longitude": 28.9882144},
    "hasMap": GOOGLE_MAPS,
    "sameAs": [GOOGLE_MAPS],
    "contactPoint": [
        {"@type": "ContactPoint", "contactType": "sales", "telephone": PHONE_CALL, "areaServed": "ZA", "availableLanguage": "en"},
        {"@type": "ContactPoint", "contactType": "customer support", "telephone": PHONE_WA, "contactOption": "WhatsApp", "areaServed": "ZA", "availableLanguage": "en"},
    ],
}


def ld(*objs):
    """JSON-LD script tags for structured data."""
    return "".join(
        '\n  <script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", **o}, ensure_ascii=False) + "</script>"
        for o in objs)


def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": n, "name": name, "item": f"{SITE}/{href}"} for n, (name, href) in enumerate(items, 1)]}
WA = "https://wa.me/27609381313?text=Hi%20AX-Channels%2C%20I%27d%20like%20to%20talk%20about%20a%20project."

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


def head(title, desc, page_cls, preload="", path="", og_image="og.jpg", jsonld="", robots="index, follow, max-image-preview:large"):
    url = f"{SITE}/{path}"
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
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
  <meta property="og:image" content="{SITE}/assets/img/{og_image}">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{title}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="{SITE}/assets/img/{og_image}">
  <meta name="theme-color" content="#0a0a0a">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="preload" href="assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
{preload}
  <link rel="stylesheet" href="assets/css/styles.css?v={V}">
  <script>if (!matchMedia('(prefers-reduced-motion: reduce)').matches) document.documentElement.classList.add('motion');</script>{jsonld}
</head>
<body class="{page_cls}">
  <a class="skip-link" href="#main">Skip to content</a>
'''


def tabs(active, home, cta=True):
    h = "" if home else "index.html"
    items = [("Home", f"{h}#home" if home else "index.html", "home"),
             ("About", "about.html", "about"),
             ("Services", "services.html", "services"),
             ("Work", "work.html", "work")]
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
            <!-- TODO image: this card reuses the SaaS service photo (service-saas-640.webp); replace it with its own image -->
            <img src="assets/img/service-saas-640.webp" width="640" height="523" alt="" loading="lazy" decoding="async">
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
    {f'<a class="btn tabs-cta" href="#contact">Start a project {NE}</a>' if cta else ''}
  </header>
'''


def contact(surface="", headline=None):
    headline = headline or "Let's build meaningful work. <i>Tell us what you are making, and we will help you take the next step.</i>"
    return f'''
    <!-- ============ CONTACT ============ -->
    <section class="section contact{surface}" id="contact" aria-labelledby="contact-title">
      <div class="channels-art channels-art--contact" data-channels="dark" data-seed="11" data-lines="36" aria-hidden="true"></div>
      <div class="container">
        <div class="say">
          <p class="eyebrow reveal">Start a project</p>
          <h2 class="say__t reveal" id="contact-title">{headline}</h2>
          <p class="say__note reveal">We reply within 24 working hours.</p>
        </div>
        <ul class="talk reveal" aria-label="Ways to contact us">
          <li><a class="row" href="{WA}" target="_blank" rel="noopener">
            <span class="label">Message</span>
            <span class="talk__value"><strong>WhatsApp: 060 938 1313</strong><span class="talk__note">The quickest way to start a conversation.</span></span>
            <span class="btn"><span class="txt">Message us</span> {NE}<span class="sr-only"> (opens in a new tab)</span></span>
          </a></li>
          <li><a class="row" href="tel:+27601020774">
            <span class="label">Phone</span>
            <span class="talk__value"><strong>Call: 060 102 0774</strong><span class="talk__note">Speak to the studio directly about your project.</span></span>
            <span class="btn btn--line"><span class="txt">Call us</span> {NE}</span>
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


def foot(home):
    return f'''  </main>

  <footer class="foot">
    <div class="container">
      <div class="foot__grid">
        <div class="foot__brand">
          <p class="foot__name reveal">AX-Channels<sup>®</sup></p>
          <p>Digital experiences, thoughtfully designed. A design studio based in Ermelo, Mpumalanga, working with clients nationwide and remotely.</p>
        </div>
        <nav aria-label="Studio">
          <p class="eyebrow">Studio</p>
          <ul>
            <li><a href="index.html">Home</a></li>
            <li><a href="about.html">About</a></li>
            <li><a href="work.html">Work</a></li>
            <li><a href="#contact">Contact</a></li>
          </ul>
        </nav>
        <nav aria-label="Services">
          <p class="eyebrow">Services</p>
          <ul>{''.join(f'<li><a href="{slug}.html">{name}</a></li>' for slug, name in SERVICE_LINKS)}</ul>
        </nav>
        <div>
          <p class="eyebrow">Contact</p>
          <ul>
            <li><a href="{WA}" target="_blank" rel="noopener">WhatsApp: 060 938 1313</a></li>
            <li><a href="tel:+27601020774">Call: 060 102 0774</a></li>
            <li><a href="mailto:hello@axchannels.co.za">hello@axchannels.co.za</a></li>
            <li><a {REVIEWS_LINK}>Google reviews<span class="sr-only"> (opens in a new tab)</span></a></li>
          </ul>
        </div>
      </div>
      <div class="strip strip--foot">
        <span>© <span data-year>2026</span> AX-Channels®</span>
        <span>Ermelo, Mpumalanga · Nationwide &amp; remote</span>
        <a href="#main">Back to top <span class="glyph">{svg('<path d="M8 13V3M4 7l4-4 4 4"/>', "", 10)}</span></a>
      </div>
    </div>

    <a class="btn wa-fab" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp us: chat with AX-Channels on 060 938 1313 (opens in a new tab)">{I_WA}<span class="txt">WhatsApp us</span> {NE}</a>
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
SERVICES = [
    ("service-web", [640, 1000], 1000, 667, "50% 30%", "Website design &amp; development", "Portrait in white headphones inside a symmetrical white corridor",
     "Professional websites that help businesses establish their digital presence, communicate their value and connect with their audiences.",
     ["Business &amp; corporate websites", "Landing pages", "E-commerce &amp; online stores", "Website redesigns", "CMS-powered websites", "Responsive experiences"],
     "Start a website project"),
    ("service-ux", [640], 640, 550, "60% 40%", "UI/UX &amp; product design", "Portrait wearing a mixed-reality headset against a blue background",
     "User-centred digital products with an emphasis on usability, functionality, consistency and intuitive interactions.",
     ["UI design", "UX design", "User flows &amp; journey mapping", "Wireframing &amp; prototyping", "Information architecture", "Design systems", "Interface audits"],
     "Design a product"),
    ("service-saas", [640, 1000], 1000, 817, "40% 40%", "SaaS &amp; enterprise dashboards", "Portrait in an orange helmet inside a clear glass dome",
     "Structured digital systems that help businesses manage information, workflows, operations and everyday business activities.",
     ["SaaS platform interfaces", "Enterprise dashboards", "Business management interfaces", "Admin &amp; operational dashboards", "Workflow &amp; process design", "Data visualisation", "Role-based experiences"],
     "Plan a dashboard system"),
    ("service-mobile", [640, 1000], 1000, 1407, "50% 35%", "Mobile application design", "Portrait holding a glowing neon heart against a yellow background",
     "Mobile application experiences that make digital services and products easier to access and use.",
     ["Mobile app UI/UX", "App architecture &amp; user flows", "Interactive prototypes", "Responsive interface systems", "Design systems &amp; developer handoff"],
     "Design a mobile app"),
    ("service-brand", [640, 1000], 1000, 819, "55% 25%", "Branding &amp; graphic design", "Portrait with a sculpted silver costume and white hair",
     "A consistent visual identity across your digital and communication channels, from the logo to everyday assets.",
     ["Logo design", "Brand identity systems", "Brand guidelines", "Marketing &amp; promotional graphics", "Digital communication assets", "Stationery &amp; visual materials"],
     "Build a brand"),
]
CASES = [
    ("FINOS", "2025–2026", ["Fintech product", "SaaS dashboard", "Interactive prototype"],
     "Our own financial command centre: it explains what matters, models big decisions and keeps AI agents under human approval.",
     "Interactive prototype (27 screens), product mockups and case study", "SaaS · Web application", DASH, ""),
    ("Meridian Capital", "2025", ["Corporate website", "Brand identity", "CMS"],
     "A financial services brand that needed to look as established online as it is in the boardroom.",
     "CMS-powered corporate site, identity system and brand guidelines", "Web · Desktop &amp; mobile", browser("meridiancapital.co.za"), " paper"),
    ("Umoya Mobility", "2025", ["Mobile app UI/UX", "Design system", "Prototyping"],
     "A mobility service made simple enough to book, track and pay for in a few taps.",
     "iOS &amp; Android flows, interactive prototypes and developer handoff", "Mobile · iOS &amp; Android", PHONE + PHONE2, ""),
]


def home():
    hero_img = img("hero-sunlit", [480, 720, 1000], 1000, 1500, "A designer with eyes closed, face tilted into a shaft of sunlight",
                   "(max-width: 899px) 92vw, 36vw", 'fetchpriority="high"')
    services_slides = "".join(
        f'<figure class="sv-slide{" is-active" if n == 0 else ""}" data-sv-slide style="--pos: {pos}">'
        + img(name, ws, w, h, "", "(max-width: 899px) 92vw, 46vw") + "</figure>"
        for n, (name, ws, w, h, pos, *_r) in enumerate(SERVICES))
    services_panels = []
    for n, (name, ws, w, h, pos, title, alt, desc, tags_, cta) in enumerate(SERVICES, 1):
        services_panels.append(f'''
            <article class="service reveal{" is-active" if n == 1 else ""}" data-service aria-labelledby="svc-{n}">
              <figure class="service-media" style="--pos: {pos}">{img(name, ws, w, h, alt, "92vw")}</figure>
              <span class="service-no">({n:02d}) / 05</span>
              <h3 id="svc-{n}"><a class="svc-link" href="{SERVICE_LINKS[n - 1][0]}.html">{title}</a></h3>
              <p class="svc-desc">{desc}</p>
              <p class="label">What's included</p>
              <ul class="tags" aria-label="What's included">{''.join(f'<li>{t}</li>' for t in tags_)}</ul>
              <div class="btn-row"><a href="{SERVICE_LINKS[n - 1][0]}.html" class="btn">Explore {lower_first(SERVICE_LINKS[n - 1][1])} {NE}</a></div>
            </article>''')
    cases = []
    for i, (name, year, tg, desc, deliv, chan, mock, surf) in enumerate(CASES):
        cases.append(f'''
          <li class="case" style="--i: {i}">
            <div class="case-card{surf}">
              <div class="case-body">
                <div class="case-top"><span class="case-no">({i + 1:02d}) / 03</span> <span class="badge"><span class="sr-only">Year: </span>{year}</span></div>
                <h3 class="case-title">{name}</h3>
                <ul class="out" aria-label="Services">{''.join(f'<li>{t}</li>' for t in tg)}</ul>
                <p class="case-desc">{desc}</p>
                <dl class="facts">
                  <div><dt>{"Delivered" if name == "FINOS" else "Scope"}</dt><dd>{deliv}</dd></div>
                  <div><dt>Channel</dt><dd>{chan}</dd></div>
                </dl>
                <a href="work/{case_slug(name)}.html" class="btn">{"Read the case study" if name == "FINOS" else "View project"}<span class="sr-only">: {name}</span> {NE}</a>
              </div>
              <div class="case-visual" aria-hidden="true">{mock}<span class="badge badge--glass">{"Case study" if name == "FINOS" else "Concept preview"}</span></div>
            </div>
          </li>''')
    preload = ('\n  <link rel="preload" as="image" href="assets/img/hero-sunlit-720.webp" '
               'imagesrcset="assets/img/hero-sunlit-480.webp 480w, assets/img/hero-sunlit-720.webp 720w, assets/img/hero-sunlit-1000.webp 1000w" '
               'imagesizes="(max-width: 899px) 92vw, 36vw" fetchpriority="high">')
    return head("AX-Channels® — Digital Experiences. Thoughtfully Designed.",
                "South African digital design studio for UX, UI, websites, mobile apps, SaaS dashboards and brand identity. Working nationwide and remotely.",
                "home", preload, "", jsonld=ld(ORG, {"@type": "WebSite", "name": "AX-Channels", "url": f"{SITE}/"})) + tabs("home", True) + f'''
  <main id="main">
    <!-- ============ HERO ============ -->
    <section class="hero" id="home" aria-labelledby="hero-title">
      <div class="hero__panel panel paper">
        <div class="hero__text">
          <p class="eyebrow reveal">Digital design studio · South Africa</p>
          <h1 class="title title--hero reveal" id="hero-title" data-fit>{esc_lines(["Digital", "experiences.", "Thoughtfully", "designed."], 2)}</h1>
          <p class="lede reveal">We help South African businesses turn ideas, operational requirements and business challenges into functional, intuitive and visually refined digital experiences.</p>
          <div class="btn-row reveal">
            <a class="btn" href="#contact">Start a project {NE}</a>
            <a class="btn btn--line" href="work.html">See the work {NE}</a>
          </div>
          <a class="rating reveal" {REVIEWS_LINK}>{STARS}<span><strong>{RATING}</strong> on Google · {REVIEW_COUNT} client reviews</span>{REVIEWS_SR}</a>
        </div>
        <figure class="hero__photo">
          {hero_img}
          <figcaption class="plate">
            <span class="plate__name">AX-Channels<sup>®</sup></span>
            <span class="plate__bars" aria-hidden="true"><i></i><i></i></span>
            <span class="plate__meta"><span>UX · UI · Digital solutions</span></span>
          </figcaption>
        </figure>
        <div class="hero__side">
          <div class="channels-art channels-art--hero" data-channels="light" data-seed="3" data-lines="24" data-spread="0.75" data-swell="0.2" aria-hidden="true"></div>
        </div>
      </div>
      <div class="strip">
        <span>AX-Channels® · Digital design studio</span>
        <span>South Africa · Nationwide &amp; remote</span>
        <a href="#about">Scroll down <span class="glyph">{svg('<path d="M8 3v10M4 9l4 4 4-4"/>', "", 10)}</span></a>
      </div>
    </section>

    <!-- ============ ABOUT ============ -->
    <section class="section" id="about" aria-labelledby="about-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">About AX-Channels</p>
          <h2 class="title reveal" id="about-title" data-fit>{esc_lines(["Design that solves", "the problem."], 1)}</h2>
          <div class="section-aside reveal">
            <p class="lede">A South African digital design studio specialising in UX, UI and digital solutions. With over three years in digital design, we turn ideas, operational requirements and business challenges into functional, intuitive and visually refined experiences.</p>
            <a href="about.html" class="btn btn--line">More about the studio {NE}</a>
          </div>
        </div>

        <div class="media-wrap reveal" data-cine="pull">
          <figure class="band">
            {img("portrait-acrylic", [640, 1024, 1400], 1400, 1005, "A designer holding a sheet of acrylic marked with brush strokes, during a studio session", "calc(100vw - 32px)", 'loading="lazy"', "55% 30%")}
            <span class="badge badge--glass">Studio · South Africa</span>
          </figure>
        </div>

        <ol class="cards" aria-label="How we think">
          <li class="card reveal" style="--d: 0"><span class="card__no">01</span><h3>UX-first mindset</h3><p>We prioritise usability, clarity and functionality rather than treating design as purely visual work.</p></li>
          <li class="card paper reveal" style="--d: 1"><span class="card__no">02</span><h3>Business-focused thinking</h3><p>We consider the commercial and operational objectives behind every project, so every design decision has a purpose.</p></li>
          <li class="card reveal" style="--d: 2"><span class="card__no">03</span><h3>Practical execution</h3><p>Clear communication, structured processes, realistic scopes and deliverables that can actually be implemented.</p></li>
        </ol>
      </div>
    </section>

    <!-- ============ SERVICES ============ -->
    <section class="services section panel paper" id="services" aria-labelledby="services-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Our services</p>
          <h2 class="title reveal" id="services-title" data-fit><span class="ln"><span>Everything your</span></span><span class="ln"><span><i>brand needs.</i><sup>(05)</sup></span></span></h2>
          <div class="section-aside reveal">
            <p class="lede">Five service lines, one standard. Strategic design, practical technology and user-centred execution, with a clear list of what every engagement includes.</p>
            <div class="btn-row">
              <a href="{wa_link("your services")}" class="btn" target="_blank" rel="noopener">Discuss on WhatsApp {NE}<span class="sr-only"> (opens in a new tab)</span></a>
              <a href="services.html" class="btn btn--line">View all services {NE}</a>
            </div>
          </div>
        </div>

        <div class="services-stage" data-services>
          <div class="services-visual" aria-hidden="true">
            <div class="sv-frame">
              {services_slides}
              <div class="sv-bars">{'<i></i>' * 5}</div>
              <div class="sv-cap"><span class="sv-count" data-sv-count>01 / 05</span><span class="sv-label" data-sv-label>Website design &amp; development</span></div>
            </div>
          </div>
          <div class="services-list">{''.join(services_panels)}
          </div>
        </div>
      </div>
    </section>

    <!-- ============ WORK ============ -->
    <section class="section" id="work" aria-labelledby="work-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Selected work</p>
          <h2 class="title reveal" id="work-title" data-fit><span class="ln"><span>Purposeful work,</span></span><span class="ln"><span><i>every channel.</i><sup>(03)</sup></span></span></h2>
          <div class="section-aside reveal">
            <p class="lede">Three projects, three channels: our own fintech product, a corporate website and a mobile app.</p>
            <a href="work.html" class="btn btn--line">View all projects {NE}</a>
          </div>
        </div>
        <ol class="case-stack" aria-label="Selected projects">{''.join(cases)}
        </ol>
      </div>
    </section>

''' + testimonials() + '''
    <!-- ============ COMMITMENT ============ -->
    <section class="section panel paper" aria-labelledby="commitment-title">
      <div class="container say">
        <p class="eyebrow reveal" id="commitment-title">Our commitment</p>
        <blockquote class="say__t" data-light>Every business has different objectives, challenges and users. We do not believe in applying the same solution to every project.</blockquote>
        <p class="say__by reveal"><strong>Understand, recommend, deliver.</strong><span>We value transparency, collaboration, quality and long-term relationships.</span></p>
      </div>
    </section>
''' + contact() + foot(True)


# ================================================================ ABOUT
def about():
    return head("About — AX-Channels® Digital Design Studio, South Africa",
                "AX-Channels is a South African digital design studio with over three years in UX, UI, websites, mobile apps, SaaS dashboards and branding.",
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
        <figure class="band reveal">
          {img("portrait-smile", [640, 834], 834, 1400, "A smiling designer in profile, lit from the side", "calc(100vw - 32px)", 'fetchpriority="high"', "50% 34%")}
          <span class="badge badge--glass">Who we are</span>
        </figure>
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
          <p class="reveal" style="--d: 1">Our work spans business websites, mobile applications, enterprise software and SaaS dashboard systems, alongside branding and visual identity. With over three years in digital design, we combine strategic thinking, user-centred design and practical digital execution to create solutions that serve both business objectives and user needs.</p>
        </div>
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
        <figure class="band reveal" data-cine="push">
          {img("portrait-sunlit", [640, 933], 933, 1400, "A designer with eyes closed, face tilted into a shaft of sunlight", "calc(100vw - 32px)", 'loading="lazy"', "50% 28%")}
          <span class="badge badge--glass">The craft</span>
        </figure>
        <dl class="toolset reveal">
          <div><dt>Industry</dt><dd>Digital design &amp; technology</dd></div>
          <div><dt>Location</dt><dd>Ermelo, Mpumalanga, South Africa</dd></div>
          <div><dt>Service area</dt><dd>Nationwide and remote</dd></div>
          <div><dt>Experience</dt><dd>Over three years in digital design</dd></div>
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
            {img("city-aerial", [480, 800], 800, 1000, "Aerial view of a city grid in monochrome", "(max-width: 899px) 92vw, 40vw", 'loading="lazy"', "50% 50%")}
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
''' + contact() + foot(False)


# ================================================================ WORK
WORK = [
    ("00", "FINOS", "2025–2026", "saas product", "Fintech product design · SaaS dashboard · Interactive prototype",
     "<strong>Financial command centre:</strong> 27-screen prototype with decision modelling and human-approved AI agents", DASH, True),
    ("01", "Vela Energy", "2025", "web brand", "Corporate website · Brand identity · Campaign graphics",
     "<strong>Full digital presence:</strong> CMS-powered corporate site, identity system, guidelines and launch communication assets", browser("velaenergy.co.za"), False),
    ("02", "Meridian Capital", "2025", "web brand", "Corporate website · Brand identity",
     "<strong>Corporate site</strong> with CMS, identity system and guidelines", browser("meridiancapital.co.za"), False),
    ("03", "Umoya Mobility", "2025", "mobile product", "Mobile app UI/UX · Design system",
     "<strong>iOS &amp; Android</strong> flows, prototypes and developer handoff", PHONE, False),
    ("04", "Kasi Kitchen", "2024", "web", "E-commerce website",
     "<strong>Online store:</strong> checkout flow, catalogue and promotional graphics", browser("kasikitchen.co.za"), False),
    ("05", "Thandi &amp; Co.", "2024", "brand web", "Brand identity · Landing page",
     "<strong>Identity system:</strong> logo, guidelines and launch landing page", browser("thandiandco.co.za"), False),
    ("06", "Altitude Health", "2024", "saas product", "Enterprise dashboard · Design system",
     "<strong>Operations dashboard:</strong> role-based views, reporting and a component library", DASH, False),
    ("07", "Lumen Skin", "2023", "brand web mobile", "Brand · E-commerce · Mobile",
     "<strong>Launch package:</strong> identity, online store and mobile app UI", PHONE, False),
]


def work():
    cards = []
    for pos, (ref, name, year, cat, svc, result, mock, featured) in enumerate(WORK, 1):
        case = name == "FINOS"  # the one project with a full case study
        href = "work/finos.html" if case else "#contact"
        status = "Case study" if case else "Concept preview"
        cta = "Read the case study" if case else "Discuss a similar project"
        cards.append(f'''
          <a href="{href}" class="work-card reveal{' featured' if featured else ''}" data-cat="{cat}">
            <div class="case-visual" aria-hidden="true">{mock}<span class="badge badge--glass ref">({pos:02d})</span><span class="badge badge--glass">{'Featured · ' if featured else ''}{status}</span><span class="btn hover-cta">{cta} {NE}</span></div>
            <div class="work-meta"><h3>{name}</h3> <span class="badge"><span class="sr-only">{"Year" if year[:4].isdigit() else "Status"}: </span>{year}</span><p>{svc}</p><p class="result">{result}</p></div>
          </a>''')
    filters = [("all", "All"), ("web", "Websites"), ("product", "UI/UX"), ("saas", "SaaS &amp; dashboards"), ("mobile", "Mobile"), ("brand", "Branding")]
    return head("Work — AX-Channels® Digital Design Studio, South Africa",
                "Selected websites, UI/UX, SaaS dashboards, mobile apps and brand identity projects by AX-Channels, a South African digital design studio.",
                "page", path="work.html", jsonld=ld({"@type": "CollectionPage", "name": "Selected work — AX-Channels", "url": f"{SITE}/work.html"}, crumbs_ld([("Home", ""), ("Work", "work.html")]))) + tabs("work", False) + f'''
  <main id="main">
    <!-- ============ PAGE HERO ============ -->
    <section class="page-hero" aria-labelledby="work-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Selected work</p>
          <h1 class="page-title reveal" id="work-title" data-fit>{esc_lines(["Purposeful work,", "every channel."], 1)}</h1>
          <div class="section-aside reveal">
            <p class="lede">Websites, product interfaces, SaaS and enterprise dashboards, mobile apps and brand identities for South African businesses.</p>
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
        <div class="work-grid" data-work-grid>{''.join(cards)}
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
''' + contact() + foot(False)


# ================================================================ CASE STUDIES (placeholders)
def case_slug(name):
    return name.lower().replace("&amp;", "and").replace(" ", "-")


def relocate(html, prefix="../"):
    """Prefix site-relative URLs for a page one folder down (work/…)."""
    import re
    keep = ("http:", "https:", "mailto:", "tel:", "#", "data:", "/", "../")

    def fix(url):
        return url if url.startswith(keep) or not url else prefix + url

    html = re.sub(r'\b(href|src)="([^"]*)"', lambda m: f'{m.group(1)}="{fix(m.group(2))}"', html)
    html = re.sub(r'\b(srcset|imagesrcset)="([^"]*)"', lambda m: m.group(1) + '="' + ", ".join(
        fix(part.strip()) for part in m.group(2).split(",")) + '"', html)
    return html


def case_page(name, year, summary):
    slug = case_slug(name)
    path = f"work/{slug}.html"
    jsonld = ld(crumbs_ld([("Home", ""), ("Work", "work.html"), (plain(name), path)]))
    html = head(f"{name} — Case study | AX-Channels", f"{plain(summary)}", "page", path=path, jsonld=jsonld,
                robots="noindex, follow") + tabs("work", False) + f'''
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

    <!-- ============ TODO: case study body ============ -->
    <section class="section" aria-labelledby="todo-title">
      <div class="container">
        <div class="todo-note">
          <p class="label" id="todo-title">TODO: case study content</p>
          <p>TODO: The brief. What the client needed and why.</p>
          <p>TODO: What we did. Process, key decisions and deliverables.</p>
          <p>TODO: The outcome. Only real, client-approved results.</p>
          <p>TODO: Images. Screens or mockups of the final work.</p>
        </div>
      </div>
    </section>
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
    home = service is None
    title = (f'<h2 class="title title--md reveal" id="reviews-title" data-fit>{esc_lines(["What clients", "say about us."], 1)}</h2>' if home
             else f'<h2 class="section-title reveal" id="reviews-title" data-fit>{esc_lines(["What clients", "say about us."], 1)}</h2>')
    cards = []
    for n, t in enumerate(items):
        meta = " · ".join(x for x in (t.get("detail"), t.get("date")) if x)
        cards.append(f'''
          <li class="quote-card{' paper' if n % 2 else ''} reveal" style="--d: {n % 3}">
            <figure>
              <span class="quote-card__stars">{STARS}<span class="label">{t.get("source", "Google")} review</span></span>
              <blockquote><p>{t["quote"]}</p></blockquote>
              <figcaption><strong>{t["name"]}</strong>{f'<span>{meta}</span>' if meta else ''}</figcaption>
            </figure>
          </li>''')
    return f'''
    <!-- ============ TESTIMONIALS ============ -->
    <section class="section" id="reviews" aria-labelledby="reviews-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">What clients say</p>
          {title}
          <div class="section-aside reveal">
            <p class="rating-sum"><strong>{RATING}</strong>{STARS}<span>{REVIEW_COUNT} Google reviews</span></p>
            <a class="btn btn--line" {REVIEWS_LINK}>Read all reviews on Google {NE}<span class="sr-only"> (opens in a new tab)</span></a>
          </div>
        </div>
        <ul class="quotes">{''.join(cards)}
        </ul>
      </div>
    </section>
'''


def sitemap():
    pages = [("", "1.0"), ("services.html", "0.9"), ("about.html", "0.8"), ("work.html", "0.8"), ("work/finos.html", "0.8")] + [(f"{slug}.html", "0.9") for slug, _ in SERVICE_LINKS]
    urls = "".join(f"  <url><loc>{SITE}/{p}</loc><priority>{pr}</priority></url>\n" for p, pr in pages)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n'


def write(fname, html):
    (ROOT / fname).write_text(html)
    print("wrote", fname)


if __name__ == "__main__":
    for fname, fn in (("index.html", home), ("about.html", about), ("work.html", work)):
        write(fname, fn())
    import service_pages  # noqa: E402  (imports this module's shared parts)
    write("services.html", service_pages.overview(sys.modules[__name__]))
    for slug, html in service_pages.build(sys.modules[__name__]):
        write(f"{slug}.html", html)
    (ROOT / "work").mkdir(exist_ok=True)
    for name, year, _tags, summary, *_rest in CASES:
        if name == "FINOS":
            continue  # has its own full case study (tools/finos_case.py)
        path, html = case_page(name, year, summary)
        write(path, html)
    import finos_case  # noqa: E402
    path, html = finos_case.page(sys.modules[__name__])
    write(path, html)
    write("sitemap.xml", sitemap())
