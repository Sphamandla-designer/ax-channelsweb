"""FINOS case study page (work/finos.html).

Every statement here is taken from the FINOS mockups and the interactive
prototype (its own copy, screens and governance rules). Nothing about a client,
results are stated: confirmed facts are that FINOS is AX-Channels' own product,
designed 2025–2026, with AX-Channels responsible for UX, UI and interaction design.
The FINOS mockup images are used on this page only.
"""

SHOTS = {
    # name: (widths, alt)
    "finos-command": ([800, 1400, 2000], "FINOS Command Center on a laptop: a morning briefing with net worth, liquid assets, investments and debt, a list of items that need attention, and a dark FINOS briefing panel"),
    "finos-decision": ([800, 1400, 2000], "FINOS Decision Room on a laptop, asking “Can I purchase a R1,500,000 property without compromising my financial goals?” with an assessment, a recommendation and key considerations"),
    "finos-scenario": ([800, 1400], "FINOS Scenario Builder on a laptop: property purchase assumptions on the left, a forecast with monthly repayment, liquidity and reserve cover on the right"),
    "finos-cashflow": ([800, 1400], "FINOS Cash Flow screen on a laptop: monthly income and expenses as paired bars with projected months shaded, and a FINOS insight panel"),
    "finos-risk": ([800, 1400], "FINOS Portfolio Risk screen on a laptop: concentration, liquidity and diversification cards, equity exposure by sector and a FINOS analysis"),
    "finos-transactions": ([800, 1400], "FINOS Transactions screen on a laptop: a filterable table of transactions with account, category, confidence and review status"),
}


VIDEO_DESC = ("A 10-second click-through of the FINOS prototype: the Command Center, Cash Flow, Investments and Portfolio Risk; "
              "Ask FINOS answering whether a R1.5m property is affordable; the Scenario Builder recalculating as the property value changes; "
              "the Decision Room; and approving an agent's action.")


def hero_video():
    """The hero: a muted click-through of the prototype (assets/video/, recorded from work/finos-prototype.html).
    main.js plays it while it is on screen when motion is allowed, with a Pause button; otherwise it keeps native controls."""
    return f'''<figure class="band shot shot--hero shot--video reveal" data-video>
          <video muted loop playsinline preload="metadata" controls width="2560" height="1600"
                 poster="assets/video/finos-click-through-poster-1600.webp" aria-label="{VIDEO_DESC}">
            <source src="assets/video/finos-click-through-1280.mp4" type="video/mp4" media="(max-width: 899px)">
            <source src="assets/video/finos-click-through-2560.mp4" type="video/mp4">
          </video>
          <figcaption class="shot__bar">
            <span>Prototype click-through</span>
            <button class="shot__toggle" type="button" data-video-toggle aria-label="Pause video" hidden>Pause</button>
          </figcaption>
        </figure>'''


def shot(b, name, sizes, eager=False):
    widths, alt = SHOTS[name]
    extra = 'fetchpriority="high"' if eager else 'loading="lazy"'
    w = widths[-1]
    return f'<figure class="band shot reveal">{b.img(name, widths, w, round(w * 0.75), alt, sizes, extra)}</figure>'


def row(b, name, eyebrow, title, body, tags, flip=False):
    tags_html = "".join(f"<li>{t}</li>" for t in tags)
    return f'''
        <article class="cs-row{' cs-row--flip' if flip else ''}">
          {shot(b, name, "(max-width: 899px) 92vw, 58vw")}
          <div class="cs-text">
            <p class="eyebrow reveal">{eyebrow}</p>
            <h3 class="section-title reveal">{title}</h3>
            {''.join(f'<p class="reveal">{p}</p>' for p in body)}
            <ul class="out reveal" aria-label="Key elements">{tags_html}</ul>
          </div>
        </article>'''


def page(b):
    path = "work/finos.html"
    title = "FINOS — Fintech product design case study | AX-Channels"
    desc = "How AX-Channels designed FINOS, a financial command centre that explains what matters, models decisions and keeps AI agents under human approval."
    jsonld = b.ld(
        {"@type": "CreativeWork", "name": "FINOS — product design case study", "url": f"{b.SITE}/{path}",
         "image": b.og_url("work/finos.html"), "creator": {"@id": f"{b.SITE}/#studio"},
         "about": "Product design for FINOS, a personal finance and wealth web application",
         "dateCreated": "2025", "copyrightHolder": {"@id": f"{b.SITE}/#studio"}},
        b.crumbs_ld([("Home", ""), ("Work", "work.html"), ("FINOS", path)]),
    )
    rows = [
        row(b, "finos-command", "Command Center", "Start with what changed, not with everything.",
            ["The first screen is a briefing rather than a wall of numbers. It greets the user, states when they last reviewed their finances, and shows net worth, liquid assets, investments and debt with their direction of travel.",
             "Below that, “Needs your attention” lists only the items that changed, each with a label, a one-line explanation and a single action: Review or Analyse. A dark FINOS briefing panel summarises the three things that matter most since the last visit."],
            ["Briefing", "Ranked by materiality", "One action per item"]),
        row(b, "finos-decision", "Decision Room", "Turn a big question into a decision you can defend.",
            ["Large financial choices are framed as the question the user actually asks: “Can I purchase a R1,500,000 property without compromising my financial goals?” The page answers it in plain language, shows the numbers that drive the answer and gives a recommendation with a confidence level.",
             "Every recommendation shows what it is based on and what it assumes. Users can challenge it: FINOS re-runs the same model with their assumption and reports whether the recommendation still holds. Saving a decision records the intent and its assumptions; FINOS does not move money or place trades."],
            ["Plain-language assessment", "Confidence and evidence", "Challenge the recommendation"], flip=True),
        row(b, "finos-scenario", "Scenario Builder", "Make the trade-off visible, then let people choose.",
            ["Assumptions sit on the left, each with a short explanation of what it changes: deposit, interest rate, term, reserve target and the running costs that are most often underestimated. The forecast on the right updates as they change.",
             "Three approaches are compared side by side. FINOS does not pick for the user; it shows what each approach protects and what it costs, so the choice stays with the person who carries the risk."],
            ["Explained assumptions", "Side-by-side approaches", "Base, optimistic and stress cases"]),
        row(b, "finos-cashflow", "Cash Flow", "Show where the month is heading, not just where it has been.",
            ["Twelve months of income and expenses sit next to six projected months, with the projection visibly shaded so it is never mistaken for history.",
             "A FINOS insight panel explains the trend in a sentence and states its confidence and the data it used, for example how many months of balance history the projection rests on."],
            ["Actual vs projected", "Insight with source data"], flip=True),
        row(b, "finos-risk", "Portfolio Risk", "Explain risk in rand, not in jargon.",
            ["Concentration, liquidity and diversification each get a clear rating against the user’s preferred range. Sector exposure is shown as bars against a single-sector ceiling, so an over-weight is obvious at a glance.",
             "The analysis translates risk into money: how much a sector drawdown would move net worth, and what a specific rebalance would change. Exploring the rebalance or asking FINOS are the next steps, never an automatic trade."],
            ["Ratings against a range", "Impact in rand", "Suggested next step"]),
        row(b, "finos-transactions", "Transactions", "Let agents prepare the work, and people approve it.",
            ["Transactions arrive categorised, each with a confidence level and a review status. Where the Month-End Finance Agent has prepared changes, the screen says so and states that nothing has been applied yet.",
             "Low-risk, high-confidence items can be approved together; anything uncertain stays in the queue for a person to check."],
            ["Category confidence", "Review status", "Batch approval for low-risk items"], flip=True),
    ]
    trust = [
        ("Autonomy levels", "Every AI agent works at a stated level: analyse, suggest, prepare or execute. The Month-End Finance Agent is capped at prepare. The agent proposes, a person approves, and FINOS records both."),
        ("Confidence with evidence", "Insights and recommendations state how confident FINOS is and why, for example “High confidence · 18 months of data across 6 sources”."),
        ("Challenge, don’t just accept", "A recommendation can be challenged. FINOS re-runs the model with the user’s assumption instead of asking them to trust a black box."),
        ("Roles and permissions", "Access is role-based, including what an AI agent may do on a member’s behalf. Roles without execution rights are blocked, and the attempt is logged."),
        ("An immutable audit trail", "Every human and agent action is recorded in order, with its outcome, and decisions keep the assumptions they were made under."),
        ("Honest about its limits", "Screens state what FINOS cannot model, flag stale data feeds, and the prototype labels itself as a demo with fictional data."),
    ]
    trust_html = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in trust)
    preload = ('\n  <link rel="preload" as="image" href="assets/video/finos-click-through-poster-1600.webp" '
               'imagesrcset="assets/video/finos-click-through-poster-800.webp 800w, assets/video/finos-click-through-poster-1600.webp 1600w" '
               'imagesizes="calc(100vw - 32px)" fetchpriority="high">')
    html = b.head(title, desc, "page", preload, path=path, jsonld=jsonld) + b.tabs("work", False) + f'''
  <main id="main">
    <!-- ============ HERO ============ -->
    <section class="page-hero" aria-labelledby="case-title">
      <div class="container">
        <nav class="crumbs reveal" aria-label="Breadcrumb" style="margin-bottom: 24px">
          <ol><li><a href="index.html">Home</a></li> <li><a href="work.html">Work</a></li> <li aria-current="page">FINOS</li></ol>
        </nav>
        <div class="section-head">
          <p class="eyebrow reveal">Independent concept · Fintech product design</p>
          <h1 class="page-title reveal" id="case-title" data-fit>{b.esc_lines(["FINOS.", "Money, explained."], 1)}</h1>
          <div class="section-aside reveal">
            <p class="lede">A financial command centre that connects accounts, investments and commitments, explains what matters, and helps people make big decisions with confidence.</p>
            <a class="btn btn--line" href="work/finos-prototype.html" target="_blank" rel="noopener">Open the interactive prototype {b.NE}<span class="sr-only"> (opens in a new tab)</span></a>
          </div>
        </div>
        <dl class="toolset cs-meta reveal">
          <div><dt>Client</dt><dd>AX-Channels (our own product)</dd></div>
          <div><dt>Year</dt><dd>2025–2026</dd></div>
          <div><dt>Product</dt><dd>Personal finance and wealth platform</dd></div>
          <div><dt>Platform</dt><dd>Web application, desktop</dd></div>
          <div><dt>Our role</dt><dd>UX, UI and interaction design</dd></div>
          <div><dt>Deliverables</dt><dd>Interactive prototype (27 screens) and product mockups</dd></div>
          <div><dt>Services</dt><dd><a href="saas-dashboard-design.html">SaaS &amp; Enterprise Systems</a>, <a href="ui-ux-design.html">UI/UX &amp; Product Design</a></dd></div>
          <div><dt>Status</dt><dd>Interactive prototype with fictional demo data</dd></div>
        </dl>
        {hero_video()}
      </div>
    </section>

    <!-- ============ OVERVIEW ============ -->
    <section class="section" aria-labelledby="overview-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Overview</p>
          <h2 class="section-title reveal" id="overview-title" data-fit>{b.esc_lines(["Numbers are easy to show.", "Meaning is harder."], 1)}</h2>
        </div>
        <div class="story-cols">
          <p class="reveal">Most finance tools are good at showing balances, charts and transactions. They are less good at saying what changed, whether it matters and what to do next. And as AI enters financial products, a new question appears: who is allowed to act, and who answers for it?</p>
          <p class="reveal" style="--d: 1">FINOS is our own product, designed around that gap. It brings accounts, cash flow, commitments, documents and investments into one place, explains them in plain language, lets people test big decisions before they make them, and gives AI agents useful work to do without ever taking the decision away from a person.</p>
        </div>
      </div>
    </section>

    <!-- ============ THE QUESTIONS ============ -->
    <section class="section panel paper" aria-labelledby="questions-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">The challenge</p>
          <h2 class="section-title reveal" id="questions-title" data-fit>{b.esc_lines(["Designed around the questions", "people ask about money."], 1)}</h2>
          <div class="section-aside reveal"><p class="lede">The product is organised into five areas, each answering one kind of question.</p></div>
        </div>
        <ol class="steps steps--out">
          <li class="reveal" style="--d: 0"><span class="step-no">01</span><h3>Where do I stand?</h3><p>Money: accounts, transactions, cash flow, bills and commitments, documents.</p></li>
          <li class="reveal" style="--d: 1"><span class="step-no">02</span><h3>How is my wealth doing?</h3><p>Wealth: portfolio, investments and risk.</p></li>
          <li class="reveal" style="--d: 2"><span class="step-no">03</span><h3>What should I know?</h3><p>Intelligence: Ask FINOS, insights and forecasts.</p></li>
          <li class="reveal" style="--d: 3"><span class="step-no">04</span><h3>What if I…?</h3><p>Decisions: the Decision Room, scenarios and a history of past decisions.</p></li>
          <li class="reveal" style="--d: 4"><span class="step-no">05</span><h3>Who does the work?</h3><p>Automations: AI agents and the approvals that keep people in control.</p></li>
        </ol>
      </div>
    </section>

    <!-- ============ PRINCIPLES ============ -->
    <section class="section" aria-labelledby="principles-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Approach</p>
          <h2 class="section-title reveal" id="principles-title" data-fit>{b.esc_lines(["Three rules", "behind every screen."], 1)}</h2>
        </div>
        <ol class="cards" style="margin-top: 0">
          <li class="card reveal" style="--d: 0"><span class="card__no">01</span><h3>Insights carry their evidence</h3><p>Every insight comes with its source data, its impact and a next step, so nothing has to be taken on trust.</p></li>
          <li class="card paper reveal" style="--d: 1"><span class="card__no">02</span><h3>Decisions are modelled and recorded</h3><p>Model a scenario, compare approaches, record the decision, with the assumptions it was made under.</p></li>
          <li class="card reveal" style="--d: 2"><span class="card__no">03</span><h3>Agents prepare, people approve</h3><p>AI does the repetitive work, a person approves anything that matters, and every action is audited.</p></li>
        </ol>
      </div>
    </section>

    <!-- ============ KEY SCREENS ============ -->
    <section class="section" style="padding-top: 0" aria-labelledby="screens-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Key design decisions</p>
          <h2 class="section-title reveal" id="screens-title" data-fit>{b.esc_lines(["Six screens,", "six decisions."], 1)}</h2>
        </div>
        <div class="cs-rows">{''.join(rows)}
        </div>
      </div>
    </section>

    <!-- ============ TRUST ============ -->
    <section class="section panel paper" aria-labelledby="trust-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Designing for trust</p>
          <h2 class="section-title reveal" id="trust-title" data-fit>{b.esc_lines(["AI that does the work,", "people who make the call."], 1)}</h2>
          <div class="section-aside reveal"><p class="lede">In a product that handles money, trust is built through structure: clear limits, visible evidence and a record of who did what.</p></div>
        </div>
        <ul class="includes reveal" aria-label="How FINOS earns trust">{trust_html}</ul>
      </div>
    </section>

    <!-- ============ VISUAL LANGUAGE ============ -->
    <section class="section" aria-labelledby="visual-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Visual language</p>
          <h2 class="section-title reveal" id="visual-title" data-fit>{b.esc_lines(["Calm by default,", "loud only when it matters."], 1)}</h2>
        </div>
        <div class="story-cols cs-visual">
            <p class="reveal">The interface is almost entirely monochrome, so colour can carry meaning: green for gains and healthy ratings, red for losses and elevated risk. Page titles are set in a condensed, uppercase display face; everything else is quiet and dense enough for real financial data.</p>
            <p class="reveal" style="--d: 1">FINOS’s own voice, its briefings, analyses and recommendations, always appears in a dark panel, so users can tell at a glance what is data and what is interpretation. The same navigation, tables, cards and status labels carry across all 27 screens of the prototype.</p>
        </div>
        <ul class="out reveal" aria-label="Key elements" style="margin-top: 24px"><li>Colour reserved for meaning</li><li>A distinct voice for FINOS</li><li>One component set, 27 screens</li></ul>
      </div>
    </section>

    <!-- ============ WHERE IT STANDS ============ -->
    <section class="section panel paper" aria-labelledby="status-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Where it stands</p>
          <h2 class="section-title reveal" id="status-title" data-fit>{b.esc_lines(["A complete, clickable", "product prototype."], 1)}</h2>
          <div class="section-aside reveal">
            <p class="lede">FINOS exists as an interactive prototype with 27 connected screens, running on fictional demo data. No real accounts are connected.</p>
            <a class="btn" href="work/finos-prototype.html" target="_blank" rel="noopener">Open the interactive prototype {b.NE}<span class="sr-only"> (opens in a new tab)</span></a>
          </div>
        </div>
        <!-- TODO: add real outcomes here once available (testing results, launch, client feedback). Do not add estimated metrics. -->
        <ul class="includes reveal" aria-label="What the prototype covers">
          <li><h3>End-to-end journeys</h3><p>From the morning briefing to a recorded property decision, every step can be clicked through.</p></li>
          <li><h3>Governance built in</h3><p>Roles, permissions, approvals and the audit trail are designed, not left for later.</p></li>
          <li><h3>Ready for validation</h3><p>A realistic prototype to test with users and stakeholders before development starts.</p></li>
          <li><h3>Ready for handoff</h3><p>Consistent components and states across every screen for a development team to build from.</p></li>
        </ul>
        <div class="btn-row" style="margin-top: 40px">
          <a class="btn" href="work/finos-prototype.html" target="_blank" rel="noopener">Open the prototype {b.NE}<span class="sr-only"> (opens in a new tab)</span></a>
          <a class="btn btn--line" href="work.html">Back to work {b.NE}</a>
          <a class="btn btn--line" href="saas-dashboard-design.html">SaaS &amp; Enterprise Systems {b.NE}</a>
        </div>
      </div>
    </section>
''' + b.contact(headline="Building a financial product? <i>Let’s make it clear, useful and trustworthy.</i>") + b.foot(False)
    return path, b.relocate(html)
