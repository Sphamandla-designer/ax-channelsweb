"""Client case study pages: work/cmaxx.html and work/lash-ramush.html.

Facts only from the owner's confirmed brief (5 Dec 2026). Never invent the
project story, results or screens.

- CMAXX: the live site is on a temporary staging domain. Never link to it or
  name it as the client's domain.
- Lash Ramush: screens may only be shown with the client logo removed and real
  data replaced with sample data. Never link to or embed their prototype.
"""

CASES = {
    "cmaxx": {
        "path": "work/cmaxx.html",
        "name": "CMAXX WiFi Solutions",
        "title": "CMAXX WiFi Solutions — Business website | AX-Channels",
        "desc": "AX-Channels designed and developed a responsive business website for CMAXX WiFi Solutions, presenting their connectivity, infrastructure and technology services.",
        "eyebrow": "Client project · Business website",
        "h1": ["CMAXX WiFi", "Solutions."],
        "lede": "A corporate website presenting connectivity, infrastructure and technology services.",
        "meta": [
            ("Client", "CMAXX WiFi Solutions"),
            ("Industry", "Connectivity and technology services"),
            ("Our role", "Website design and development"),
            ("Deliverables", "Responsive business website"),
            ("Services", '<a href="website-design-development.html">Website Design &amp; Development</a>'),
            ("Status", "Built; launching on the client's own domain"),
        ],
        "plate": "Business website",
        "plate_note": "OWNER: replace this plate with CMAXX website screenshots: the homepage on desktop and the same page on a phone. "
                      "Capture from the staging site but crop out the browser address bar: the staging domain must not appear.",
        "delivered": [
            ("Website design", "The structure, layout and visual design of the CMAXX business website."),
            ("Website development", "The website built and developed by AX-Channels."),
            ("Responsive layouts", "A responsive business website that works on desktop and mobile."),
        ],
        "story_note": "OWNER: add the CMAXX project story here: what the client needed and what was delivered. Do not add metrics that are not confirmed.",
        "service": ("website-design-development.html", "Website Design &amp; Development"),
        "similar": "Need a business website?",
    },
    "lash": {
        "path": "work/lash-ramush.html",
        "name": "Lash Ramush Investment",
        "title": "Lash Ramush Investment — Fleet logistics app design | AX-Channels",
        "desc": "AX-Channels designed a fleet logistics mobile app for Lash Ramush Investment: user flows, interface design and an interactive prototype for development.",
        "eyebrow": "Client project · Mobile app design",
        "h1": ["Lash Ramush", "Investment."],
        "lede": "A mobile app designed for fleet logistics, delivered as an interactive prototype for development.",
        "meta": [
            ("Client", "Lash Ramush Investment"),
            ("Industry", "Fleet logistics"),
            ("Our role", "Mobile app UX/UI design and prototyping"),
            ("Deliverables", "User flows, interface design and an interactive prototype"),
            ("Services", '<a href="mobile-app-design.html">Mobile App Design</a>, <a href="ui-ux-design.html">UI/UX &amp; Product Design</a>'),
            ("Status", "Design and prototype delivered; app development is outside our scope"),
        ],
        "plate": "Fleet logistics app",
        "plate_note": "OWNER: replace this plate with Lash Ramush app screens. Remove the client logo and replace all real data "
                      "(names, registrations, routes, figures) with sample data. Do not link to or embed the prototype.",
        "delivered": [
            ("User flows", "The journeys through the fleet logistics app, mapped before interface design."),
            ("Interface design", "Mobile UX/UI design for the app's screens."),
            ("Interactive prototype", "A clickable prototype prepared as the design deliverable for development."),
        ],
        "story_note": "OWNER: add the Lash Ramush project story here: what the client needed and what was delivered. Do not add metrics that are not confirmed.",
        "service": ("mobile-app-design.html", "Mobile App Design"),
        "similar": "Planning a mobile app?",
    },
}


def page(b, key):
    c = CASES[key]
    path = c["path"]
    jsonld = b.ld(b.crumbs_ld([("Home", ""), ("Work", "work.html"), (c["name"], path)]))
    meta = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in c["meta"])
    delivered = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in c["delivered"])
    svc_href, svc_name = c["service"]
    html = b.head(c["title"], c["desc"], "page", path=path, jsonld=jsonld) + b.tabs("work", False) + f'''
  <main id="main">
    <!-- ============ HERO ============ -->
    <section class="page-hero" aria-labelledby="case-title">
      <div class="container">
        <nav class="crumbs reveal" aria-label="Breadcrumb" style="margin-bottom: 24px">
          <ol><li><a href="index.html">Home</a></li> <li><a href="work.html">Work</a></li> <li aria-current="page">{c["name"]}</li></ol>
        </nav>
        <div class="section-head">
          <p class="eyebrow reveal">{c["eyebrow"]}</p>
          <h1 class="page-title reveal" id="case-title" data-fit>{b.esc_lines(c["h1"], 1)}</h1>
          <div class="section-aside reveal">
            <p class="lede">{c["lede"]}</p>
            <a class="btn btn--line" href="work.html">Back to work {b.NE}</a>
          </div>
        </div>
        <dl class="toolset cs-meta reveal">{meta}</dl>
        <!-- {c["plate_note"]} -->
        <div class="case-visual case-visual--plate case-visual--wide reveal" aria-hidden="true"><span>{c["plate"]}</span></div>
      </div>
    </section>

    <!-- ============ WHAT WE DELIVERED ============ -->
    <section class="section panel paper" aria-labelledby="delivered-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">What we delivered</p>
          <h2 class="section-title reveal" id="delivered-title">What we delivered.</h2>
        </div>
        <!-- {c["story_note"]} -->
        <ul class="includes reveal" aria-label="What we delivered">{delivered}</ul>
      </div>
    </section>

    <!-- ============ SIMILAR PROJECT ============ -->
    <section class="section" aria-labelledby="similar-title">
      <div class="container">
        <div class="work-next similar reveal">
          <p><strong id="similar-title">Similar project? {c["similar"]}</strong> <span>See the packages and prices for {svc_name}.</span></p>
          <a href="{svc_href}#pricing" class="btn">See {svc_name} pricing {b.NE}</a>
        </div>
      </div>
    </section>
''' + b.contact() + b.foot(False)
    return path, b.relocate(html)


def build(b):
    for key in CASES:
        yield page(b, key)
