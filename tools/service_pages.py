"""The five service pages: content and layout.

Content rules: no invented timelines, client names or metrics. Prices come
only from tools/pricing.py (confirmed by the owner); related work only from
the confirmed projects in tools/build-pages.py.
Everything here restates the AX-Channels company profile or describes how a
piece of work is done. Pages are built by tools/build-pages.py.
"""
from urllib.parse import quote

from pricing import BUNDLES, PRICING, RELATED, pkg_id, show_price, starting_price

# The Fleet logistics client "Why it's here" line on the UI/UX and Mobile pages (owner, Dec 2026). Never the client logo,
# the product name or the client's abbreviation (owner, Dec 2026). Driver names in the prototype are sample data.
LASH_WHY = ("Built for drivers on patchy signal: job updates and sign-offs save on the phone and send when signal returns, GPS confirms arrival at the site, and the receiver signs on the driver’s phone.")

SERVICES = [
    {
        "slug": "branding-graphic-design",
        "bundles": True,
        "work_why": {
            "skypro": "The identity was applied across the website, business cards and company portfolio.",
        },
        "connects": (
            "Every other service uses your brand system.",
            "Starting here means your <a href=\"website-design-development.html\">website</a>, <a href=\"mobile-app-design.html\">app</a> and <a href=\"saas-dashboard-design.html\">dashboards</a> match from day one.",
        ),
        "why": [
            "Designed for screens first: the identity has to work as an app icon, a dashboard header and a WhatsApp profile picture, not only on paper",
            "Guidelines your team can actually follow, with templates instead of a 40-page PDF.",
            "The same system carries into your website and product if you build them with us.",
        ],
        "eyebrow": "Branding &amp; digital identity",
        "title": "Branding &amp; Digital Identity in Johannesburg | AX-Channels",
        "desc": "More than a logo: an identity system that works on your website, app, socials and invoices. Branding packages from R1,999.",
        "service_type": "Branding and digital identity",
        "h1": ["A brand people recognise", "everywhere you show up."],
        "lede": "More than a logo: an identity system that works on your website, app, socials and invoices. Packages from R1,999.",
        "overview_title": ["Recognisable", "wherever you show up."],
        "overview": [
            "A brand is what people remember about you after they have scrolled past. A logo on its own will not do that: recognition comes from using the same voice, colours, type and imagery every time, on every channel.",
            "We design identities as systems. We start with what your business stands for and who it serves, then create the logo, the supporting elements and the guidelines that keep everything consistent, from your website and social media to invoices and signage.",
        ],
        "included": [
            ("Logo design", "A distinctive mark that works small and large, in colour and in one colour."),
            ("Brand identity systems", "Colour, typography, imagery and graphic elements that work together."),
            ("Brand guidelines", "Clear rules your team and suppliers can follow."),
            ("Marketing &amp; promotional graphics", "Campaign artwork, adverts, brochures and presentations."),
            ("Digital communication assets", "Social media templates, email headers and digital banners."),
            ("Stationery &amp; visual materials", "Business cards, letterheads, invoices and branded documents."),
        ],
        "for": [
            ("New businesses", "Starting with an identity that looks established.", "Launch"),
            ("Growing businesses", "Outgrowing a logo that was made in a hurry.", "Refresh"),
            ("Established brands", "Bringing scattered materials back into one system.", "Unify"),
            ("Teams launching a product", "A distinct identity for a new offer.", "New offer"),
        ],
        "process": [
            ("Discovery", "Your business, audience, competitors and how you want people to feel.", ["Brand brief", "Competitor review"], "A brand brief, and a written scope and quote."),
            ("Strategy", "Positioning, personality and the direction the identity should take.", ["Brand direction", "Moodboards"], "A brand direction and moodboards to approve."),
            ("Design", "Logo concepts, then the colour, typography and graphic system around the chosen route.", ["Logo concepts", "Identity system"], "Logo concepts, then the identity system around the route you choose."),
            ("Apply", "The identity applied to real materials, so you can see it working.", ["Applications", "Templates"], "The identity shown on real materials and templates."),
            ("Handoff", "Guidelines and every file format you need for print and digital.", ["Brand guidelines", "Asset library"], "Brand guidelines and your logo in every format, in one asset library."),
        ],
        "deliverables": [
            ("Your logo in every format", "Colour, one-colour and reversed, for print and screen."),
            ("Brand guidelines", "Colour, type, logo use and examples."),
            ("Templates", "For social media, documents and presentations."),
            ("An organised asset library", "So anyone producing material uses the right files."),
        ],
        "work": ["05", "01", "07"],
        "faq": [
            ("Is a logo enough, or do I need a full identity?", "A logo is the starting point. If you produce marketing material, a website or social content, a simple identity system and guidelines keep everything consistent and save time later."),
            ("Can you refresh our existing brand instead of starting over?", "Yes. If your brand has recognition worth keeping, we can refine the logo and build a clearer system around it rather than replacing it."),
            ("Which file formats will I receive?", "Vector and image formats for print and digital use, including versions for light and dark backgrounds, organised in one asset library."),
            ("Do you design marketing material once the brand is done?", "Yes. We design campaign graphics, social media assets, presentations and stationery using the new identity."),
            ("Will the brand work on our website and app?", "Yes. Because we also design websites and apps, the identity is created with digital use in mind from the start."),
        ],
        "contact": "Ready to look as good as your work? <i>Tell us about your business and where your brand needs to show up.</i>",
    },
    {
        "slug": "website-design-development",
        # shown only once their screenshots exist (build-pages.py SHOTS): both sites are offline
        "needs_shot": ("mpsik", "skypro"),
        "bundles": True,
        "work_why": {
            "cmaxx": "A responsive business website we designed and developed, presenting the client's connectivity and technology services.",
            "mpsik": "A website for a law firm, designed and built by us. The site is no longer online, so it isn't linked.",
            "skypro": "Built on the identity we designed, alongside the business cards and company portfolio. The site is no longer online, so it isn't linked.",
        },
        "connects": (
            "Uses your <a href=\"branding-graphic-design.html\">brand system</a>, or we make one with <a href=\"branding-graphic-design.html\">Logo Essentials</a>.",
            "When you need bookings, a client portal or an <a href=\"mobile-app-design.html\">app</a>, the same design carries over.",
        ),
        "why": [
            "Fixed packages, not open-ended hourly quotes.",
            "Designed for phones first, because that's where most of your visitors arrive.",
            "You can update it yourself, with a walkthrough of the CMS.",
        ],
        "eyebrow": "Website design &amp; development",
        "title": "Website Design &amp; Development in Johannesburg | AX-Channels",
        "desc": "Fast, clear, phone-first websites for South African businesses on fixed packages from R2,999, built on your brand and ready to grow.",
        "service_type": "Website design and development",
        "h1": ["A website that turns", "visitors into enquiries."],
        "lede": "Fast, clear, phone-first sites for South African businesses on fixed packages from R2,999, built on your brand and ready to grow.",
        "overview_title": ["A website should", "earn its keep."],
        "overview": [
            "Your website is often the first conversation a customer has with your business. If it is slow, unclear or hard to use on a phone, that conversation ends early. We design websites around what your visitors need to find and what your business needs them to do: call, enquire, book or buy.",
            "Every site starts with structure and content, not decoration. We plan the pages, set the hierarchy, design the interface and build it responsive from the smallest phone up, with the technical foundations that search engines and slow connections need.",
        ],
        "included": [
            ("Business &amp; corporate websites", "Multi-page sites that explain who you are, what you offer and why you can be trusted."),
            ("Landing pages", "Focused pages for a campaign, product or service, built around a single action."),
            ("E-commerce &amp; online stores", "Catalogue, product pages, cart and checkout flows designed to reduce drop-off."),
            ("Website redesigns", "A review of what works and what does not, then a clearer structure and a modern interface."),
            ("CMS-powered websites", "Content your team can update without a developer: pages, posts, products and media."),
            ("Responsive experiences", "Layouts designed for phones, tablets and desktops, not shrunk from one to the other."),
        ],
        "for": [
            ("Startups", "Launching a first professional presence.", "Launch"),
            ("Small &amp; medium businesses", "Replacing an outdated or do-it-yourself site.", "Upgrade"),
            ("Established companies", "Bringing the site in line with the brand and the business today.", "Redesign"),
            ("Retail &amp; product brands", "Selling online with a store customers can trust.", "Sell"),
        ],
        "process": [
            ("Discovery", "We learn your business, audience, competitors and goals, and agree what the site must achieve.", ["Goals &amp; audience", "Content inventory"], "Agreed goals, a content inventory, and a written scope and quote."),
            ("Strategy", "The sitemap, page priorities and the journey from first visit to enquiry.", ["Sitemap", "User journeys"], "A sitemap and the journey from first visit to enquiry."),
            ("Design", "Wireframes, then the visual interface for mobile and desktop, reviewed with you.", ["Wireframes", "UI design"], "Wireframes and the visual design for mobile and desktop."),
            ("Build", "A responsive, accessible build with the CMS, forms and integrations you need.", ["Responsive build", "CMS setup"], "A responsive build with your CMS, forms and integrations."),
            ("Refine", "Testing across devices, performance and search basics, then launch and handover.", ["Testing &amp; launch", "Walkthrough"], "A tested, live website and a walkthrough of the CMS."),
        ],
        "deliverables": [
            ("A live, responsive website", "Tested on phones, tablets and desktops."),
            ("Search-ready foundations", "Page titles and descriptions, clean headings, a sitemap and fast-loading images."),
            ("A CMS your team can use", "With a walkthrough, so updates do not have to wait for us."),
            ("Design files and assets", "Everything you need to extend the site later."),
        ],
        "work": ["01", "02", "04"],
        "faq": [
            ("How much does a website cost?", "Website packages are listed in the pricing section above: Starter Website R2,999, Business Website R5,999 and Advanced Website from R8,999. Brand + website bundles start at R4,499. Complex e-commerce, booking systems and custom integrations are quoted separately."),
            ("What happens to my domain and hosting?", "<!-- OWNER: confirm this matches the quote template -->You own every file and the source code at handover. Before work starts, we agree in writing who registers your domain and hosting, who renews them, and when renewals are due, so nothing lapses without warning."),
            ("Can you redesign my existing website?", "Yes. We start by reviewing your current site, what visitors do on it and what is holding it back, then decide with you whether to refresh it or rebuild it."),
            ("Will I be able to update the website myself?", "Yes, if you need to. A CMS-powered site lets your team edit pages, posts, products and images, and we show you how before handover."),
            ("Will my website work well on mobile phones?", "Every site we design is responsive, and we design the mobile layout on purpose rather than shrinking the desktop one, because many visitors arrive on a phone."),
            ("Do you work with businesses outside my city?", "Yes. We are remote-first and work with clients across South Africa through calls, video meetings, WhatsApp and shared design files."),
        ],
        "contact": "Ready for a website that works? <i>Tell us about your business and what the site needs to do.</i>",
    },
    {
        "slug": "ui-ux-design",
        "choose": True,
        "work_why": {
            "lash": LASH_WHY,
            "finos": "Independent concept, not client work: our own product, taken from UX and UI design to a 27-screen interactive prototype.",
        },
        "connects": (
            "The method behind our app and system design. Uses your <a href=\"branding-graphic-design.html\">brand system</a>.",
            "Leads into <a href=\"mobile-app-design.html\">Mobile App Design</a> or <a href=\"saas-dashboard-design.html\">SaaS &amp; Enterprise Systems</a> once the direction is clear.",
        ),
        "why": [
            "Tested before code: prototypes are checked with real users before your developers spend time building",
            "Built for handoff: specs and components your developers can use as-is",
            "Works with what you have: we audit and improve existing products, not only new ones",
        ],
        "eyebrow": "UI/UX &amp; product design",
        "title": "UI/UX &amp; Product Design in Johannesburg | AX-Channels",
        "desc": "We find where users get stuck and fix it, before your developers build it or after it's live. UX reviews from R3,999.",
        "service_type": "UI/UX and product design",
        "h1": ["Products people can use", "without asking for help."],
        "lede": "We find where users get stuck and fix it, before your developers build it or after it's live. UX reviews from R3,999.",
        "overview_title": ["Clear for users,", "useful for business."],
        "overview": [
            "Good interface design is mostly invisible. People find what they need, understand what will happen next and finish the task without thinking about the screen. Getting there takes research, structure and many small decisions made on purpose.",
            "We design the experience before the visuals: who the users are, what they are trying to do and where they get stuck. We turn that into flows, wireframes and prototypes you can test, and finally into an interface and design system your developers can build from.",
        ],
        "included": [
            ("UX design", "User goals and journeys that shape the product before any screen is drawn."),
            ("UI design", "Clear, consistent interfaces with a hierarchy that guides people to the next step."),
            ("User flows &amp; journey mapping", "Every path through the product mapped, so gaps and dead ends surface early."),
            ("Wireframing &amp; prototyping", "Structure first, then clickable prototypes to test ideas before they are built."),
            ("Information architecture", "Navigation, labels and content grouped the way your users think."),
            ("Design systems", "Reusable components and rules that keep the product consistent as it grows."),
            ("Interface audits", "A structured review of an existing product, with prioritised usability fixes."),
        ],
        "for": [
            ("Startups", "Shaping a new product before development starts.", "New product"),
            ("Product teams", "Adding design capacity or a design system.", "Scale"),
            ("Businesses with existing software", "Fixing the usability problems users complain about.", "Improve"),
            ("Agencies &amp; developers", "Partnering on the design side of a build.", "Partner"),
        ],
        "process": [
            ("Discovery", "Conversations with stakeholders, user goals and a review of what exists today.", ["Problem statement", "User goals"], "A problem statement and user goals, with a written scope and quote."),
            ("Structure", "Flows and information architecture that define how the product works.", ["User flows", "Sitemap"], "User flows and a sitemap."),
            ("Design", "Wireframes, then high-fidelity UI with real content and edge cases.", ["Wireframes", "UI design"], "Wireframes, then UI screens with every state designed."),
            ("Prototype", "Clickable prototypes to walk through with stakeholders and users before code is written.", ["Prototype", "Feedback"], "A clickable prototype, walked through with your stakeholders and users."),
            ("Handoff", "Specifications, components and support while your developers build.", ["Design system", "Developer handoff"], "A design system and specifications your developers build from."),
        ],
        "deliverables": [
            ("Mapped user flows", "Every key journey, including errors and empty states."),
            ("An interactive prototype", "To test with users and align stakeholders."),
            ("Production-ready UI", "Mobile and desktop screens with every state designed."),
            ("A design system and handoff", "Components, styles and specifications for developers."),
        ],
        "work": ["00", "03", "07"],
        "faq": [
            ("What is the difference between UI and UX design?", "UX design is how the product works: the structure, flows and decisions that make a task easy. UI design is how it looks and feels on screen: layout, typography, components and states. We do both, and the UI follows from the UX."),
            ("Do I need UX design if I already have a developer?", "Usually, yes. Developers build what is specified. UX design decides what should be specified, which saves rework on problems that would otherwise only appear after launch."),
            ("Can you work with our existing product and team?", "Yes. We can audit your current product, design new features inside it or build a design system around it, working alongside your developers and product owners."),
            ("What do we receive at the end?", "Organised design files, an interactive prototype, documented components and specifications your developers can build from."),
            ("Do you test designs before they are built?", "Yes. We walk prototypes through with stakeholders and, where the project allows, with real or representative users, so usability issues are caught before development."),
        ],
        "contact": "Have a product that should be easier to use? <i>Tell us who your users are and where they get stuck.</i>",
    },
    {
        "slug": "saas-dashboard-design",
        "choose": True,
        "work_why": {
            "finos": "Independent concept, not client work: role-based access, dashboard structure and data visualisation, shown in a 27-screen prototype.",
        },
        "connects": (
            "Uses your <a href=\"branding-graphic-design.html\">brand system</a>.",
            "Pairs with <a href=\"mobile-app-design.html\">Mobile App Design</a> when field staff need an app and the office needs the dashboard behind it.",
        ),
        "why": [
            "Designed by role: each person sees what they need to act on, not every number in the system",
            "Rolled out without breaking habits: changes are phased so teams aren't retrained overnight",
            "Works with your existing developers and tech, including older systems.",
        ],
        "eyebrow": "SaaS &amp; enterprise systems",
        "title": "SaaS &amp; Enterprise Systems in Johannesburg | AX-Channels",
        "desc": "Dashboards, admin tools and workflows designed around the decisions your people make every day. UX reviews from R3,999.",
        "service_type": "SaaS and enterprise dashboard design",
        "h1": ["Systems your team uses", "instead of the spreadsheet."],
        "lede": "Dashboards, admin tools and workflows designed around the decisions your people make every day. UX reviews from R3,999.",
        "overview_title": ["Complex systems,", "made workable."],
        "overview": [
            "Dashboards and internal systems are where work actually happens. When they are cluttered or inconsistent, teams lose time, make mistakes and fall back on spreadsheets. The goal is a system people can rely on every day.",
            "We start with the work itself: who uses the system, what decisions they make and which information they need at each step. From there we design the workflows, data views and role-based screens, built on a component library that keeps a large product consistent.",
        ],
        "included": [
            ("SaaS platform interfaces", "Products with onboarding, settings, billing and the core workspace."),
            ("Enterprise dashboards", "One clear view of the metrics and records a team needs to act on."),
            ("Business management interfaces", "Tools for orders, clients, staff, stock and the records behind them."),
            ("Admin &amp; operational dashboards", "Back-office screens designed for speed, bulk actions and accuracy."),
            ("Workflow &amp; process design", "Multi-step processes mapped and simplified before they become screens."),
            ("Data visualisation", "Charts and tables chosen for the decision they support."),
            ("Role-based experiences", "Different views and permissions for each role, from operator to manager."),
        ],
        "for": [
            ("SaaS companies", "Designing or redesigning a platform.", "Platform"),
            ("Operations teams", "Replacing spreadsheets with one system.", "Operations"),
            ("Organisations", "Modernising internal tools and older systems.", "Modernise"),
            ("Growing businesses", "Adding reporting and management on top of daily work.", "Scale"),
        ],
        "process": [
            ("Discovery", "Conversations with the people who use the system, and a review of the data, roles and current tools.", ["Roles &amp; permissions", "Data inventory"], "A map of roles, permissions and data, with a written scope and quote."),
            ("Structure", "Workflows, navigation and the information each role needs, mapped end to end.", ["Workflow maps", "Information architecture"], "Workflow maps and the information architecture."),
            ("Design", "Dashboards, tables, forms and states designed on a shared component library.", ["UI design", "Component library"], "Dashboard, table and form designs on a shared component library."),
            ("Prototype", "Key workflows prototyped and reviewed with real users before the build.", ["Prototype", "Review sessions"], "Key workflows prototyped and reviewed with real users."),
            ("Handoff", "Documented components, states and rules for your development team.", ["Design system", "Developer handoff"], "A documented component library and specifications for your developers."),
        ],
        "deliverables": [
            ("Workflow and role maps", "How work moves through the system, for each role."),
            ("Dashboard and screen designs", "Including tables, filters, forms, and empty and error states."),
            ("Data visualisation guidelines", "Which chart answers which question, applied consistently."),
            ("A documented component library", "So new features stay consistent as the product grows."),
        ],
        "work": ["00", "06", "03"],
        "faq": [
            ("Can you redesign an existing system without disrupting users?", "Yes. We can phase changes, starting with the workflows that cause the most friction, and keep familiar patterns where they work so teams do not have to relearn everything."),
            ("Do you design for different user roles?", "Yes. Role-based design is part of every dashboard project: we map what each role needs to see and do, and design the views and permissions around that."),
            ("Can you work with our developers and existing technology?", "Yes. We design within your platform's constraints and hand over components and specifications your developers can implement."),
            ("How do you handle a lot of data on one screen?", "By deciding what each user needs to act on first, then using hierarchy, filters, sensible defaults and the right chart or table for each question."),
            ("Is the work done remotely?", "Yes. We run discovery, reviews and handoff remotely with teams across South Africa, using video calls and shared design files."),
        ],
        "contact": "Is your team working around its tools? <i>Tell us about the system and the people who use it.</i>",
    },
    {
        "slug": "mobile-app-design",
        "choose": True,
        "work_why": {
            "lash": LASH_WHY,
        },
        "connects": (
            "Uses your <a href=\"branding-graphic-design.html\">brand system</a>.",
            "Pairs with <a href=\"saas-dashboard-design.html\">SaaS &amp; Enterprise Systems</a> for the admin side and with your <a href=\"website-design-development.html\">website</a> for downloads and sign-ups.",
        ),
        "why": [
            "Designed for South African conditions: patchy signal, data costs and older Android phones",
            "Prototypes you can tap through and test before any code is written.",
            "Clean handoff for iOS and Android developers.",
        ],
        "sub_note": "Need it built? We'll refer you to developers we trust.",
        "eyebrow": "Mobile app design",
        "title": "Mobile App Design in Johannesburg | AX-Channels",
        "desc": "Booking, paying, tracking: apps designed around the one task your customers open them for. Design and prototype from R5,999, handed off to your developers.",
        "service_type": "Mobile app design",
        "h1": ["An app that gets the job", "done in a few taps."],
        "lede": "Booking, paying, tracking: designed around the one task your customers open the app for. Design and prototype from R5,999, handed off to your developers.",
        "overview_title": ["Designed for the", "phone in your hand."],
        "overview": [
            "For many people, a phone is the main way to reach a service. An app has a few seconds to prove it is worth keeping, on a small screen, often on a patchy connection and used with one hand.",
            "We design apps around the core task: booking, paying, tracking or managing an account. We plan the architecture and flows, design for iOS and Android conventions, prototype the key journeys and hand over a design system your developers can build from.",
        ],
        "included": [
            ("Mobile app UI/UX", "Screens and interactions designed for touch, thumbs and small screens."),
            ("App architecture &amp; user flows", "Navigation, screens and journeys planned before visual design."),
            ("Interactive prototypes", "Clickable prototypes to test and share before development."),
            ("Responsive interface systems", "Layouts that adapt across phone sizes and, where needed, tablets."),
            ("Design systems &amp; developer handoff", "Components, specifications and assets ready for iOS and Android builds."),
        ],
        "for": [
            ("Startups", "Launching an app-first product.", "Launch"),
            ("Service businesses", "Letting customers book, pay or track on their phones.", "Access"),
            ("Companies with a web platform", "Extending an existing product to mobile.", "Extend"),
            ("Teams with an existing app", "Improving usability, ratings and retention.", "Improve"),
        ],
        "process": [
            ("Discovery", "Your users, the core task and how the app fits your business and existing systems.", ["Core tasks", "Platform goals"], "The core tasks and platform goals, with a written scope and quote."),
            ("Structure", "The app architecture, navigation model and flows for every key journey.", ["App map", "User flows"], "An app map and user flows for every key journey."),
            ("Design", "Screens for iOS and Android conventions, with every state designed.", ["UI design", "States &amp; edge cases"], "iOS and Android screens with every state designed."),
            ("Prototype", "Clickable prototypes of the main journeys to test before the build.", ["Prototype", "Feedback"], "A tap-through prototype of the main journeys."),
            ("Handoff", "A design system, assets and specifications for your developers.", ["Design system", "Developer handoff"], "A design system, assets and specifications for your developers."),
        ],
        "deliverables": [
            ("App architecture and flows", "Every journey mapped, including onboarding and errors."),
            ("iOS and Android screens", "Designed for each platform's conventions."),
            ("An interactive prototype", "Of the key journeys, to test and to pitch."),
            ("Developer handoff", "Components, assets and specifications."),
        ],
        "work": ["03", "07", "06"],
        "faq": [
            ("Do you design for both iOS and Android?", "Yes. We design one coherent product and adapt navigation, controls and patterns to each platform's conventions where it matters."),
            ("Do you also build the app?", "Our service is the design of the app: architecture, UI/UX, prototypes and handoff. We work alongside your developers, or the development team you appoint, through the build. Need it built? We'll refer you to developers we trust."),
            ("Can you improve an app we already have?", "Yes. We review the current app, what users say about it and where they drop off, then redesign the journeys that matter most."),
            ("What is an interactive prototype for?", "It lets you tap through the app before it is built, so you can test ideas with users, align your team and brief developers with fewer surprises."),
            ("Will the design work on different phone sizes?", "Yes. We design a responsive interface system so layouts hold up from small Android phones to larger screens."),
        ],
        "contact": "Planning an app? <i>Tell us what your users need to do on their phones.</i>",
    },
]

CHAPTERS = [("overview", "Overview"), ("included", "Included"), ("pricing", "Pricing"), ("process", "Process"), ("for", "Who it's for"),
            ("work", "Work"), ("faq", "FAQ"), ("contact", "Contact")]



def plain(html):
    """Text for structured data: drop comments and tags, unescape the entities used in the copy."""
    import re
    return re.sub(r"<!--.*?-->|<[^>]+>", "", html).replace("&amp;", "&")


# The old shared reasons, used only until a page has its own three.
GENERIC_WHY = [
    "UX-first mindset: usability, clarity and function come before decoration, so the result works for the people who use it",
    "Business-focused thinking: every design decision is tied to a commercial or operational goal you can point to",
    "Practical execution: clear communication, realistic scopes and deliverables your team can actually implement",
]


def why_item(text):
    """'Title: explanation' (or 'Title, explanation') -> h3 and paragraph, same words;
    a sentence with neither becomes the h3 alone."""
    head, sep, rest = text.partition(": ")
    if not sep:
        head, sep, rest = text.partition(", ")
    if not sep:
        return f"<h3>{text}</h3>"
    rest = rest[0].upper() + rest[1:]
    return f"<h3>{head}.</h3><p>{rest if rest.endswith('.') else rest + '.'}</p>"


def bundle_card(b, i, bundle):
    name, rec, pkgs, was, price, save = bundle
    msg = b.wa_msg(f"Hi AX-Channels, I'm interested in the {name} bundle ({' + '.join(pkgs)}).")
    items = "".join(f"<li>{x}</li>" for x in pkgs) + f"<li>Bought separately: {was}</li><li><strong>You save {save}</strong></li>"
    return f'''
          <li class="card price{' paper price--rec' if rec else ''} reveal" style="--d: {i}">
            <div class="price__top"><h3>{name} bundle</h3>{'<span class="badge">Recommended</span>' if rec else ''}</div>
            <p class="price__amt">{price}</p>
            <ul class="price__list">{items}</ul>
            <a class="btn{'' if rec else ' btn--line'}" href="{msg}" target="_blank" rel="noopener">Ask about the {name} bundle {b.NE}<span class="sr-only"> (opens WhatsApp in a new tab)</span></a>
          </li>'''


def bundles_section(b):
    """Brand + Website bundles (Branding and Website pages), on the pricing card component."""
    cards = "".join(bundle_card(b, i, x) for i, x in enumerate(BUNDLES))
    return f'''
    <!-- ============ BUNDLES ============ -->
    <section class="section" id="bundles" aria-labelledby="bundles-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Brand + website bundles</p>
          <h2 class="section-title reveal" id="bundles-title" data-fit>{b.esc_lines(["Your brand and website,", "designed together."], 1)}</h2>
          <div class="section-aside reveal"><p class="lede">The brand system feeds straight into the website design, so you don't pay for the same decisions twice. Complete Brand System and Advanced Website are quoted together instead.</p></div>
        </div>
        <ol class="cards prices">{cards}
        </ol>
      </div>
    </section>
'''


def connects_section(b, s):
    """How this service uses the others and what it leads into (after "What you receive")."""
    if not s.get("connects"):
        return ""
    uses, leads = s["connects"]
    return f'''
    <!-- ============ HOW THIS CONNECTS ============ -->
    <section class="section" id="connects" aria-labelledby="connects-title">
      <div class="container">
        <div class="section-head">
          <h2 class="section-title reveal" id="connects-title" data-fit>{b.esc_lines(["How this connects."])}</h2>
        </div>
        <div class="story-cols">
          <p class="reveal">{uses}</p>
          <p class="reveal" style="--d: 1">{leads}</p>
        </div>
      </div>
    </section>
'''


def page(b, n, s):
    slug, short = b.SERVICE_LINKS[n]
    url = f"{b.SITE}/{slug}.html"
    wa = f"{b.WA_BASE}?text=" + quote(f"Hi AX-Channels, I'd like to talk about {plain(short).lower()}.")

    jsonld = b.ld(
        {
            "@type": "Service",
            "@id": f"{url}#service",
            "name": plain(short),
            "serviceType": s["service_type"],
            "description": plain(s["desc"]),
            "url": url,
            "provider": b.ORG,
            "areaServed": {"@type": "Country", "name": "South Africa"},
            "hasOfferCatalog": {
                "@type": "OfferCatalog", "name": plain(short),
                "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": plain(t), "description": d}} for t, d in s["included"]],
            },
        },
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in s["faq"]]},
        b.crumbs_ld([("Home", ""), ("Services", "services.html"), (plain(short), f"{slug}.html")]),
    )

    included = "".join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in s["included"])
    def step(i, t, d, outs, get=""):
        got = f'<p class="step-get"><strong>You get:</strong> {get}</p>' if get else ""
        return (f'<li class="reveal" style="--d: {i}"><span class="step-no">{i + 1:02d}</span><h3>{t}</h3><p>{d}</p>{got}'
                f'<ul class="out" aria-label="Outputs">{"".join(f"<li>{o}</li>" for o in outs)}</ul></li>')
    process = "".join(step(i, *st) for i, st in enumerate(s["process"]))
    why = "".join(f'''
          <li class="card{' paper' if i == 1 else ''} reveal" style="--d: {i}"><span class="card__no">{i + 1:02d}</span>{why_item(t)}</li>'''
                  for i, t in enumerate(s.get("why", GENERIC_WHY)))
    audience = "".join(f'<li><h3>{t}</h3><p>{d}</p><span class="badge">{tag}</span></li>' for t, d, tag in s["for"])
    deliver = "".join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in s["deliverables"])
    keys = [k for k in RELATED[slug] if k not in s.get("needs_shot", ()) or b.has_shot(k)]
    cards = "".join(b.project_card(k, why=s.get("work_why", {}).get(k)) for k in keys)
    pr = PRICING[slug]
    price_cards = "".join(f'''
          <li class="card price{' paper price--rec' if rec else ''} reveal" id="{pkg_id(pname)}" style="--d: {i}">
            <div class="price__top"><h3>{b.esc(pname)}</h3>{'<span class="badge">Recommended</span>' if rec else ''}</div>
            <p class="price__amt">{show_price(price)}</p>
            <ul class="price__list" aria-label="{b.esc(pname)} includes">{"".join(f"<li>{b.esc(x)}</li>" for x in items)}</ul>
            <a class="btn{' ' if rec else ' btn--line'}" href="{b.wa_msg(f"Hi AX-Channels, I'm interested in the {pname} package ({pr['service']}).")}" target="_blank" rel="noopener">Ask about {b.esc(pname)} {b.NE}<span class="sr-only"> (opens WhatsApp in a new tab)</span></a>
          </li>''' for i, (pname, price, rec, items) in enumerate(pr["packages"]))
    pricing = f'''
    <!-- ============ PRICING ============ -->
    <section class="section" id="pricing" aria-labelledby="pricing-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Pricing</p>
          <h2 class="section-title reveal" id="pricing-title">{b.esc(pr["service"])} pricing.</h2>
          <div class="section-aside reveal"><p class="lede">{pr["lede"]}</p></div>
        </div>
        <ol class="cards prices" aria-label="{b.esc(pr["service"])} packages">{price_cards}
        </ol>{f'''
        <p class="price__note reveal">{pr["note"]}</p>''' if pr["note"] else ""}{f'''
        <p class="price__note reveal"><a class="hp-link" href="services.html#choose" data-cta="pricing-choose">Not sure which you need? Compare UI/UX, SaaS and mobile {b.NE}</a></p>''' if s.get("choose") else ""}
      </div>
    </section>
''' + (bundles_section(b) if s.get("bundles") else "")
    faq = "".join(f'''
          <details class="acc__row">
            <summary><span class="acc__no">{i + 1:02d}</span><span class="acc__q">{q}</span><span class="acc__pm" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M3 8h10"/><path class="v" d="M8 3v10"/></svg></span></summary>
            <div class="acc__a"><p>{a}</p></div>
          </details>''' for i, (q, a) in enumerate(s["faq"]))
    others = "".join(f'<li><a href="{sl}.html"><span>{nm}</span>{b.NE}</a></li>' for sl, nm in b.SERVICE_LINKS if sl != slug)
    others += f'<li><a href="services.html"><span>All services</span>{b.NE}</a></li>'
    chapters = "".join(f'<a href="#{cid}">{label}</a>' for cid, label in CHAPTERS)
    stem = b.SERVICE_BLURBS[slug][1]
    preload = ""

    return b.head(s["title"], s["desc"], "page svc", preload, f"{slug}.html", jsonld=jsonld) + b.tabs("services", False, cta=False) + f'''
  <nav class="chapters" aria-label="On this page">{chapters}<i class="chapters__bar" aria-hidden="true"></i></nav>

  <main id="main">
    <!-- ============ HERO ============ -->
    <section class="svc-hero" aria-labelledby="svc-title">
      <div class="svc-hero__stage">
        <div class="svc-hero__art" aria-hidden="true">{b.illo(stem)}</div>
        <nav class="crumbs reveal" aria-label="Breadcrumb">
          <ol><li><a href="index.html">Home</a></li><li><a href="services.html">Services</a></li><li aria-current="page">{short}</li></ol>
        </nav>
        <p class="eyebrow reveal">{s.get("eyebrow") or f"Service {n + 1:02d} / 05"}</p>
        <h1 class="page-title reveal" id="svc-title" data-fit>{b.esc_lines(s["h1"], 1)}</h1>
      </div>
      <div class="hx__index reveal" style="--d: 4">
        <div class="hx__lead"><p class="hx__lede">{s["lede"]}</p>{f'''
          <p class="hx__note">{s["sub_note"]}</p>''' if s.get("sub_note") else ""}</div>
        <div class="hx__act">
          <div class="btn-row">
            <a class="btn" href="{wa}" target="_blank" rel="noopener">Discuss on WhatsApp {b.NE}<span class="sr-only"> (opens in a new tab)</span></a>
            <a class="btn btn--line" href="#included">See what's included {b.svg('<path d="M8 3v10M4 9l4 4 4-4"/>', "i i--down")}</a>
          </div>
          <p class="hx__note">{b.HERO_NOTE}</p>
        </div>
        {b.hero_rating()}
      </div>
    </section>

    <!-- ============ OVERVIEW ============ -->
    <section class="section" id="overview" aria-labelledby="overview-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Overview</p>
          <h2 class="section-title reveal" id="overview-title" data-fit>{b.esc_lines(s["overview_title"], 1)}</h2>
        </div>
        <div class="story-cols">
          <p class="reveal">{s["overview"][0]}</p>
          <p class="reveal" style="--d: 1">{s["overview"][1]}</p>
        </div>
      </div>
    </section>

    <!-- ============ WHAT'S INCLUDED ============ -->
    <section class="section panel paper" id="included" aria-labelledby="included-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">What's included</p>
          <h2 class="section-title reveal" id="included-title" data-fit>{b.esc_lines(["What we design", "and deliver."], 1)}</h2>
          <div class="section-aside reveal"><p class="lede">Choose one, or combine them. Every engagement is scoped to what your business needs.</p></div>
        </div>
        <ul class="includes reveal" aria-label="Services included">{included}</ul>
      </div>
    </section>
''' + pricing + f'''
    <!-- ============ PROCESS ============ -->
    <section class="section" id="process" aria-labelledby="process-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">How we work</p>
          <h2 class="section-title reveal" id="process-title" data-fit>{b.esc_lines(["Five steps,", "no surprises."], 1)}</h2>
          <div class="section-aside reveal"><p class="lede">A structured process with clear outputs at every step, and you see the work as it develops.</p></div>
        </div>
        <ol class="steps steps--out">{process}</ol>
      </div>
    </section>

    <!-- ============ WHO IT'S FOR + WHAT YOU GET ============ -->
    <section class="section" id="for" aria-labelledby="for-title">
      <div class="container split-cols">
        <div>
          <p class="eyebrow reveal">Who it's for</p>
          <h2 class="section-title reveal" id="for-title" style="margin-top: 24px" data-fit>{b.esc_lines(["Built for businesses", "at every stage."], 1)}</h2>
          <ul class="roles reveal">{audience}</ul>
        </div>
        <div>
          <p class="eyebrow reveal">What you receive</p>
          <h2 class="section-title reveal" style="margin-top: 24px" data-fit>{b.esc_lines(["Yours to keep", "and build on."], 1)}</h2>
          <ul class="includes includes--1 reveal" aria-label="What you receive">{deliver}</ul>
        </div>
      </div>
    </section>
''' + connects_section(b, s) + f'''
    <!-- ============ WHY US ============ -->
    <section class="section" aria-labelledby="why-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal" id="why-title">Why AX-Channels</p>
        </div>
        <ol class="cards" style="margin-top: 0" aria-label="Why AX-Channels">{why}
        </ol>
      </div>
    </section>

    <!-- ============ RELATED WORK ============ -->
    <section class="section panel paper" id="work" aria-labelledby="related-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Related work</p>
          <h2 class="section-title reveal" id="related-title" data-fit>{b.esc_lines(["Projects in", "this channel."], 1)}</h2>
          <div class="section-aside reveal">
            <p class="lede">Client projects and concepts related to this service.</p>
            <a class="btn btn--line" href="work.html">View all work {b.NE}</a>
          </div>
        </div>
        <div class="work-grid work-grid--3">{cards}
        </div>
      </div>
    </section>

''' + b.testimonials(slug) + f'''
    <!-- ============ FAQ ============ -->
    <section class="section" id="faq" aria-labelledby="faq-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Questions</p>
          <h2 class="section-title reveal" id="faq-title" data-fit>{b.esc_lines(["Frequently", "asked questions."], 1)}</h2>
          <div class="section-aside reveal"><p class="lede">Something else on your mind? Ask us on WhatsApp and we will answer directly.</p></div>
        </div>
        <div class="acc reveal">{faq}
        </div>
      </div>
    </section>

    <!-- ============ OTHER SERVICES ============ -->
    <section class="section" aria-labelledby="more-title">
      <div class="container split-cols">
        <div>
          <p class="eyebrow reveal">Other services</p>
          <h2 class="section-title reveal" id="more-title" style="margin-top: 24px" data-fit>{b.esc_lines(["One studio,", "every channel."], 1)}</h2>
        </div>
        <ul class="link-list reveal">{others}</ul>
      </div>
    </section>
''' + b.contact(headline=s["contact"]) + b.foot(False)


def build(b):
    assert [s["slug"] for s in SERVICES] == [slug for slug, _ in b.SERVICE_LINKS]
    return [(s["slug"], page(b, n, s)) for n, s in enumerate(SERVICES)]


# ================================================================ SERVICES OVERVIEW
GOALS = [
    ("Be found online and turn visitors into enquiries", "website-design-development"),
    ("Sell products online", "website-design-development"),
    ("Make our product easier to use", "ui-ux-design"),
    ("Plan a new product before it is built", "ui-ux-design"),
    ("Replace spreadsheets with one system", "saas-dashboard-design"),
    ("Give each team its own view of the work", "saas-dashboard-design"),
    ("Reach customers on their phones", "mobile-app-design"),
    ("Look consistent and recognisable everywhere", "branding-graphic-design"),
]

OVERVIEW_FAQ = [
    ("Can you combine services in one project?", "Yes. Many projects span more than one channel, such as a brand identity and the website that launches it, or a dashboard and its mobile app. We scope them together so the result is consistent."),
    ("How do we get started?", "Send a short message on WhatsApp, call or email us with what you are making and what you need. We will set up a conversation to understand the project, then come back with a proposal."),
    ("How much do your services cost?", "Branding from R1,999, websites from R2,999, UI/UX and SaaS work from R3,999 with a UX Review, and mobile app design from R5,999. Website and branding packages are fixed for the scope listed, and two Brand + Website bundles start at R4,499. UI/UX, mobile app and SaaS prices are starting points, and we confirm a quotation once the scope is agreed."),
    ("Do you work with clients across South Africa?", "Yes. We are remote-first and work nationwide through calls, video meetings, WhatsApp and shared design files."),
    ("What makes AX-Channels different?", "One studio for your brand, website, product, systems and apps. You get one brief, one design system and one point of contact, with scope and cost agreed before work starts and replies within 24 working hours."),
]

# Tells the three overlapping product services apart (#choose)
PRODUCT_SERVICES = [
    ("ui-ux-design", "The method and the entry point for any product, new or existing.",
     "Start here if users get stuck, or if you're not sure yet. A UX Review from R3,999 finds where and what to fix first."),
    ("saas-dashboard-design", "Systems your team uses inside the business.",
     "Dashboards, admin tools and workflows for staff, so the team stops working around the system in spreadsheets."),
    ("mobile-app-design", "Apps your customers use on their phones.",
     "Booking, paying or tracking, designed around the one task people open the app for. Design and prototype, handed to your developers."),
]

# The five steps (moved here from the home page, which now shows a three-step summary).
# Step names and wording match the company profile; outputs are what each step produces.
PROCESS_OUTPUTS = [["Goals", "Brief"], ["Scope", "Quote", "Timeline"], ["Structure", "Wireframes", "UI design"],
                   ["Build", "Prototype", "Handoff"], ["Handover", "Support"]]


def faq_html(items):
    return "".join(f'''
          <details class="acc__row">
            <summary><span class="acc__no">{i + 1:02d}</span><span class="acc__q">{q}</span><span class="acc__pm" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M3 8h10"/><path class="v" d="M8 3v10"/></svg></span></summary>
            <div class="acc__a"><p>{a}</p></div>
          </details>''' for i, (q, a) in enumerate(items))


def service_card(b, n, slug, title, tags=(), hx="h2"):
    """One service card (services overview, and the services section on the home page): number,
    starting price, title, the problem it solves, how it connects to the other services, optional
    included tags and the service illustration. Alternate cards are paper."""
    surface = " paper" if n % 2 else ""
    problem, connects = b.SERVICE_PITCH[slug]
    tag_html = f'''
              <ul class="out" aria-label="Included">{"".join(f"<li>{t}</li>" for t in tags)}</ul>''' if tags else ""
    return f'''
          <li class="case-card svc-card{surface} reveal" style="--i: {n}">
            <div class="case-body">
              <div class="case-top"><span class="case-no">({n + 1:02d}) / 05</span><span class="badge">{starting_price(slug)}</span></div>
              <{hx} class="case-title"><a class="svc-link" href="{slug}.html">{title}</a></{hx}>
              <p class="case-desc">{problem}</p>
              <p class="svc-note"><strong>How it connects:</strong> {connects}</p>{tag_html}
              <div class="btn-row">
                <a class="btn" href="{slug}.html" data-cta="service-{slug}">Explore service {b.NE}</a>
              </div>
            </div>
            <div class="svc-card__media">{b.illo(b.SERVICE_BLURBS[slug][1], "", "light" if surface else "dark")}</div>
          </li>'''


def overview(b):
    url = f"{b.SITE}/services.html"
    cards = []
    for n, (s, (slug, short)) in enumerate(zip(SERVICES, b.SERVICE_LINKS)):
        cards.append(service_card(b, n, slug, short, [t for t, _ in s["included"]], "h2"))
    names = dict(b.SERVICE_LINKS)
    product = "".join(f'<li><h3><a href="{sl}.html">{names[sl]}</a>: {what}</h3><p>{more}</p></li>' for sl, what, more in PRODUCT_SERVICES)
    goals = "".join(
        f'<li><a href="{sl}.html" data-preview="{b.ILLO_DIR}/{b.SERVICE_BLURBS[sl][1]}-dark.svg"><span class="goal">{g}</span><span class="badge">{names[sl]}</span>{b.NE}</a></li>'
        for g, sl in GOALS)
    process = "".join(
        f'<li class="reveal" style="--d: {i}"><span class="step-no">{i + 1:02d}</span><h3>{t}</h3><p>{d}</p>'
        f'<ul class="out" aria-label="Outputs">{"".join(f"<li>{o}</li>" for o in outs)}</ul></li>'
        for i, ((t, d), outs) in enumerate(zip(b.HOME_PROCESS, PROCESS_OUTPUTS)))

    jsonld = b.ld(
        {"@type": "CollectionPage", "name": "Digital design services — AX-Channels", "url": url,
         "about": {"@id": f"{b.SITE}/#studio"},
         "mainEntity": {"@type": "ItemList", "itemListElement": [
             {"@type": "ListItem", "position": n, "url": f"{b.SITE}/{slug}.html", "name": plain(short)}
             for n, (slug, short) in enumerate(b.SERVICE_LINKS, 1)]}},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in OVERVIEW_FAQ]},
        b.crumbs_ld([("Home", ""), ("Services", "services.html")]),
    )
    return b.head("Digital Design Services in South Africa | AX-Channels",
                  "Branding, websites, UI/UX, SaaS dashboards and mobile apps from one South African design studio. Compare services and find the right fit.",
                  "page", path="services.html", jsonld=jsonld) + b.tabs("services", False) + f'''
  <main id="main">
    <!-- ============ HERO ============ -->
    <section class="page-hero" aria-labelledby="services-title">
      <div class="container">
        <nav class="crumbs reveal" aria-label="Breadcrumb" style="margin-bottom: 24px">
          <ol><li><a href="index.html">Home</a></li><li aria-current="page">Services</li></ol>
        </nav>
        <div class="section-head" style="margin-bottom: 0">
          <p class="eyebrow reveal">Services</p>
          <h1 class="page-title reveal" id="services-title" data-fit>{b.esc_lines(["Five services,", "one system."], 1)}</h1>
          <div class="section-aside reveal">
            <p class="lede">One studio for your brand, website, apps and systems. Start with what you need now. Everything we make is designed to connect to what comes next.</p>
            <div class="btn-row">
              <a class="btn" href="{b.wa_link()}" target="_blank" rel="noopener">Discuss on WhatsApp {b.NE}<span class="sr-only"> (opens in a new tab)</span></a>
              <a class="btn btn--line" href="#choose">Help me choose {b.svg('<path d="M8 3v10M4 9l4 4 4-4"/>', "i i--down")}</a>
            </div>
          </div>
        </div>
        <ul class="proof reveal" aria-label="About AX-Channels" style="margin-top: 40px">
          <li><a {b.REVIEWS_LINK}>Read our Google reviews{b.REVIEWS_SR}</a></li>
          <li><strong>Johannesburg and Ermelo</strong>&nbsp;· nationwide &amp; remote</li>
        </ul>
      </div>
    </section>

    <!-- ============ ALL SERVICES ============ -->
    <section class="section" aria-label="All services">
      <div class="container">
        <ol class="svc-cards">{''.join(cards)}
        </ol>
      </div>
    </section>

    <!-- ============ CHOOSE ============ -->
    <section class="section panel paper" id="choose" aria-labelledby="choose-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Not sure which you need?</p>
          <h2 class="section-title reveal" id="choose-title" data-fit>{b.esc_lines(["Start from what", "you want to achieve."], 1)}</h2>
          <div class="section-aside reveal"><p class="lede">Pick the goal closest to yours. If it spans more than one, we will combine services in one plan.</p></div>
        </div>
        <ul class="includes includes--1 reveal" style="margin: 0 0 40px">{product}</ul>
        <ul class="goal-list reveal">{goals}</ul>
      </div>
    </section>

    <!-- ============ PROCESS ============ -->
    <section class="section" id="process" aria-labelledby="process-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">How we work</p>
          <h2 class="section-title reveal" id="process-title" data-fit>{b.esc_lines(["Five steps,", "from first conversation to delivery."], 1)}</h2>
          <div class="section-aside reveal"><p class="lede">The same structured steps behind every engagement, with clear outputs and regular reviews. You'll know what we're working towards, where the project stands and what happens next.</p></div>
        </div>
        <ol class="steps steps--out">{process}</ol>
      </div>
    </section>

    <!-- ============ FAQ ============ -->
    <section class="section" aria-labelledby="faq-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Questions</p>
          <h2 class="section-title reveal" id="faq-title" data-fit>{b.esc_lines(["Frequently", "asked questions."], 1)}</h2>
        </div>
        <div class="acc reveal">{faq_html(OVERVIEW_FAQ)}
        </div>
      </div>
    </section>
''' + b.contact() + b.foot(False)
