"""Privacy Policy and Terms of Service pages.

DRAFTS: written for AX-Channels to review (ideally with a legal adviser)
before the site is published. They describe the site as it is built: an
enquiry form that only opens WhatsApp, no cookies, no analytics, and every asset served from the site
itself. Update them if that changes (for example, adding analytics or a
contact form).
"""

UPDATED = "5 December 2026"

PRIVACY = [
    ("Who we are", [
        "AX-Channels is a digital design and development studio based in Johannesburg, Gauteng and Ermelo, Mpumalanga, South Africa. "
        "This policy explains how we handle personal information when you visit axchannels.co.za or contact us, "
        "in line with the Protection of Personal Information Act, 2013 (POPIA).",
    ]),
    ("What we collect", [
        "<strong>When you browse the website.</strong> The website has no analytics and no advertising, and it does "
        "not set cookies. Its enquiry form does not send or store anything itself: it opens WhatsApp with the details "
        "you typed, and nothing is sent until you press send in WhatsApp. Its fonts, images and scripts are served from the site itself. "
        "Like any website, our hosting provider may keep standard technical logs (such as IP address, browser type "
        "and the pages requested) to run and secure the service.",
        "<strong>When you contact us.</strong> If you email, call or message us on WhatsApp, we receive the details "
        "you share: usually your name, contact details, business name and information about your project.",
        "<strong>When we work together.</strong> During a project we keep the information needed to deliver it, such "
        "as contact people, project requirements, feedback and invoicing details.",
    ]),
    ("How we use it", [
        "We use your information to reply to your enquiry, prepare proposals, deliver and support the work we have "
        "agreed, invoice for it and keep records we are required to keep. We do not sell your information or use it "
        "for unrelated marketing.",
    ]),
    ("Who we share it with", [
        "We share information only where it is needed to do the work or required by law: for example with the "
        "email, messaging and file-sharing services we use, or with a subcontractor working on your project under "
        "the same confidentiality obligations. WhatsApp and email are run by third parties under their own privacy "
        "policies.",
    ]),
    ("How long we keep it", [
        "We keep enquiry details for as long as the conversation is active and project records for as long as needed "
        "for the project, support and our legal and tax obligations. After that we delete or anonymise them.",
    ]),
    ("Keeping it secure", [
        "We take reasonable technical and organisational steps to protect personal information against loss, misuse "
        "and unauthorised access. No method of transmission or storage is completely secure, but we work to keep the "
        "risk low.",
    ]),
    ("Your rights", [
        "Under POPIA you may ask what personal information we hold about you, ask us to correct or delete it, and "
        "object to how it is used. Email <a href=\"mailto:hello@axchannels.co.za\">hello@axchannels.co.za</a> and we "
        "will respond within a reasonable time.",
        "If you are not satisfied with our response, you may complain to the Information Regulator of South Africa.",
    ]),
    ("Changes to this policy", [
        "We may update this policy from time to time. The date at the top of the page shows when it last changed.",
    ]),
    ("Contact", [
        "Questions about this policy: <a href=\"mailto:hello@axchannels.co.za\">hello@axchannels.co.za</a>.",
    ]),
]

TERMS = [
    ("About these terms", [
        "These terms apply to your use of axchannels.co.za, the website of AX-Channels, a digital design and "
        "development studio based in Johannesburg, Gauteng and Ermelo, Mpumalanga, South Africa. By using the website you agree to them.",
    ]),
    ("Information on the website", [
        "The website describes our services and work in general terms. It is not an offer, a quote or a contract. "
        "Scope, timelines, deliverables and fees for any project are set out in a written proposal or agreement, and "
        "those documents govern our work together.",
    ]),
    ("Our work and examples", [
        "Some projects shown on the website are our own products or concept work; where that is the case we say so. "
        "Client names and reviews are shown with permission and quoted as written.",
    ]),
    ("Intellectual property", [
        "The website's content, including its text, design, graphics and code, belongs to AX-Channels or is used "
        "under licence. You may view it and share links to it, but you may not copy, reproduce or reuse it for "
        "commercial purposes without our written permission. Ownership of work created for clients is set out in "
        "each project agreement.",
    ]),
    ("Links to other websites", [
        "The website links to services such as WhatsApp and Google. We are not responsible for their content or "
        "practices.",
    ]),
    ("Availability and liability", [
        "We aim to keep the website accurate and available but cannot guarantee that it will always be complete, "
        "current or uninterrupted. To the extent the law allows, AX-Channels is not liable for loss arising from use "
        "of the website. Nothing in these terms limits rights you have under the Consumer Protection Act, 2008 or "
        "other applicable law.",
    ]),
    ("Privacy", [
        "How we handle personal information is described in our <a href=\"privacy.html\">Privacy Policy</a>.",
    ]),
    ("Governing law", [
        "These terms are governed by the laws of the Republic of South Africa.",
    ]),
    ("Changes and contact", [
        "We may update these terms from time to time; the date at the top of the page shows when they last changed. "
        "Questions: <a href=\"mailto:hello@axchannels.co.za\">hello@axchannels.co.za</a>.",
    ]),
]


def page(b, slug, title, h1, lede, sections):
    body = "".join(
        f'''
          <section class="legal__part" aria-labelledby="{slug}-{n}">
            <h2 id="{slug}-{n}">{h}</h2>
            {"".join(f"<p>{p}</p>" for p in ps)}
          </section>''' for n, (h, ps) in enumerate(sections, 1))
    return b.head(f"{title} — AX-Channels®", lede, "page", path=f"{slug}.html",
                  jsonld=b.ld({"@type": "WebPage", "name": title, "url": f"{b.SITE}/{slug}.html"},
                              b.crumbs_ld([("Home", ""), (title, f"{slug}.html")]))) + b.tabs("", False, contact_href="index.html#contact") + f'''
  <main id="main">
    <section class="page-hero" aria-labelledby="{slug}-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Last updated {UPDATED}</p>
          <h1 class="home-t reveal" id="{slug}-title">{h1}</h1>
          <div class="section-aside reveal">
            <p class="lede">{lede}</p>
          </div>
        </div>
      </div>
    </section>
    <section class="section legal-wrap">
      <div class="container">
        <div class="legal">{body}
        </div>
      </div>
    </section>
''' + b.foot(False, contact_href="index.html#contact")


def build(b):
    yield "privacy.html", page(b, "privacy", "Privacy Policy", "Privacy <i>Policy</i>",
                               "How AX-Channels handles personal information when you visit the website or work with us.", PRIVACY)
    yield "terms.html", page(b, "terms", "Terms of Service", "Terms of <i>Service</i>",
                             "The terms that apply when you use the AX-Channels website.", TERMS)
