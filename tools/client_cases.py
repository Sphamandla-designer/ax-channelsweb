"""Client case study page: work/cmaxx.html. (Fleet logistics client is tools/fleet_case.py.)

Facts only from the owner's confirmed brief (5 Dec 2026). Never invent the
project story, results or screens.

- CMAXX: the live site is on a temporary staging domain. Never link to it or
  name it as the client's domain.
"""

CASES = {
    "cmaxx": {
        "path": "work/cmaxx.html",
        "name": "CMAXX WiFi Solutions",
        "title": "CMAXX WiFi Solutions — Business website | AX-Channels",
        "desc": "AX-Channels designed and developed a responsive business website for CMAXX WiFi Solutions, presenting its connectivity and technology services.",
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
