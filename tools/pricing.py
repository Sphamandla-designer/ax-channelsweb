"""Confirmed service pricing (owner, 5 Dec 2026; UX Review and bundles, 14 Dec 2026).

Publish exactly as given. Do not add VAT, hosting, domain, payment-term,
discount or free-offer statements: none are confirmed. The only confirmed
saving is the two Brand + Website bundles in BUNDLES, shown in rands.

price: "R2,999" (fixed), "R8,999+" (shown as "From R8,999") or "Custom quote".
"""

FIXED = "Fixed packages. Prices are fixed for the scope listed."
PROJECT = "Project-based. Prices shown are starting points; we confirm a quotation once the scope is agreed."

# One entry offer, listed with the same name, price and scope on the UI/UX and SaaS pages.
UX_REVIEW = ("UX Review", "R3,999+", False, [
    "Up to 3 core user flows", "A written report with prioritised fixes", "A 45-minute walkthrough call"])


def pkg_id(name):
    """The id of a package's pricing card, e.g. "UX/UI Design Sprint" -> "pkg-ux-ui-design-sprint"."""
    import re
    return "pkg-" + re.sub(r"[^a-z0-9]+", "-", name.lower().replace("&amp;", "&")).strip("-")


def ux_review_note(here):
    """Points bigger scopes from the UX Review to the Design Sprint (UI/UX page) and Dashboard & Workflow
    Design (SaaS page), each linked to its pricing card: in-page on its own page, across pages otherwise."""
    def link(text, page):
        href = ("" if page == here else f"{page}.html") + "#" + pkg_id(text)
        return f'<a href="{href}">{text}</a>'
    return (f"Bigger scopes than a UX Review move to the {link('UX/UI Design Sprint', 'ui-ux-design')} (from R8,999) "
            f"or {link('Dashboard &amp; Workflow Design', 'saas-dashboard-design')} (from R14,999).")

PRICING = {
    "website-design-development": {
        "service": "Website Design & Development",
        "lede": FIXED,
        "packages": [
            ("Starter Website", "R2,999", False, [
                "Single-page website", "Up to 5 content sections", "Responsive design",
                "Contact and WhatsApp integration", "Basic on-page SEO", "One revision round"]),
            ("Business Website", "R5,999", True, [
                "Up to 5 pages", "Customised visual design", "Responsive development", "Contact and enquiry forms",
                "WhatsApp integration", "Basic on-page SEO", "Two revision rounds"]),
            ("Advanced Website", "R8,999+", False, [
                "Up to 10 pages, subject to scope", "More tailored layouts and functionality", "CMS or blog where required",
                "Advanced forms or integrations", "Enhanced on-page SEO", "Two revision rounds"]),
        ],
        "note": "Complex e-commerce, booking systems and custom integrations are quoted separately.",
    },
    "ui-ux-design": {
        "service": "UI/UX & Product Design",
        "lede": PROJECT,
        "packages": [
            UX_REVIEW,
            ("UX/UI Design Sprint", "R8,999+", False, [
                "Requirements and user-flow definition", "Wireframes for an agreed scope", "Interface design",
                "Interactive prototype", "Design review"]),
            ("Product Design Engagement", "R18,000+", False, [
                "Product discovery", "Information architecture", "Detailed UX/UI design", "Design system foundations",
                "Interactive prototype", "Developer handoff"]),
        ],
        "note": "Final cost depends on the product, number of workflows, screens, complexity and deliverables. " + ux_review_note("ui-ux-design"),
    },
    "mobile-app-design": {
        "service": "Mobile App Design",
        "lede": PROJECT,
        "packages": [
            ("App UX Foundation", "R5,999+", False, [
                "Requirements review", "Core user journeys", "App structure", "Initial wireframes"]),
            ("MVP App Design", "R18,000+", False, [
                "Core app user flows", "UI design for agreed screens", "Interactive prototype",
                "Essential component library", "Developer handoff"]),
            ("Full App Product Design", "Custom quote", False, [
                "Multiple user roles", "Complex workflows", "Extended screen coverage", "Design system",
                "Detailed interaction specifications", "Developer handoff"]),
        ],
        "note": "These packages cover design and prototyping, not mobile application development.",
    },
    "saas-dashboard-design": {
        "service": "SaaS & Enterprise Systems",
        "lede": PROJECT,
        "packages": [
            UX_REVIEW,
            ("Dashboard & Workflow Design", "R14,999+", False, [
                "Dashboard information architecture", "Defined business workflows", "Interface design",
                "Data visualisation", "Interactive prototype"]),
            ("Enterprise Product Design", "Custom quote", False, [
                "Multiple system modules", "Complex user roles and permissions", "Extensive workflow design",
                "Design system", "Detailed interface specifications", "Developer handoff"]),
        ],
        "note": "Large ERP, SaaS and enterprise engagements require discovery and a written scope before quotation. " + ux_review_note("saas-dashboard-design"),
    },
    "branding-graphic-design": {
        "service": "Branding & Digital Identity",
        "lede": FIXED,
        "packages": [
            ("Logo Essentials", "R1,999", False, [
                "Primary logo design", "Logo variations", "Basic colour and typography selection",
                "Exported digital logo files"]),
            ("Brand Identity", "R4,999", False, [
                "Logo suite", "Colour palette", "Typography system", "Basic brand guidelines",
                "Selected business stationery"]),
            ("Complete Brand System", "R8,999+", False, [
                "Comprehensive visual identity", "Logo suite and brand assets", "Detailed brand guidelines",
                "Business stationery", "Social media templates", "Digital brand applications"]),
        ],
        "note": "",
    },
}

# Brand + Website bundles (Branding and Website pages). No bundle for the top tiers:
# Complete Brand System and Advanced Website are quoted together instead.
# (name, recommended, included packages, price separately, bundle price, saving)
BUNDLES = [
    ("Launch", False, ["Logo Essentials", "Starter Website"], "R4,998", "R4,499", "R499"),
    ("Growth", True, ["Brand Identity", "Business Website"], "R10,998", "R9,499", "R1,499"),
]

# Related work on each service page: confirmed project keys (tools/build-pages.py PROJECTS)
RELATED = {
    "branding-graphic-design": ["skypro"],
    "website-design-development": ["cmaxx", "mpsik", "skypro"],
    "ui-ux-design": ["lash", "finos"],
    "saas-dashboard-design": ["finos"],
    "mobile-app-design": ["lash"],
}


def show_price(price):
    """'R8,999+' -> 'From R8,999'; fixed prices and 'Custom quote' unchanged."""
    return f"From {price[:-1]}" if price.endswith("+") else price


def starting_price(slug):
    first = PRICING[slug]["packages"][0][1]
    return f"From {first.rstrip('+')}"
