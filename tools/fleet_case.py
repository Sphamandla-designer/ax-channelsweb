"""The driver app case study for Fleet logistics client: work/fleet-driver-app.html (same URL as the earlier, shorter page).

Client work for Fleet logistics client, built on the FINOS case study's components and
section order (tools/finos_case.py). Rules for this page:
- Never show the client's logo, the product's name or the client's abbreviation (owner, Dec 2026):
  not in copy, screens, video, share image, file names or the prototype. The client's full name is fine.
- Every screen and the video come from the client's prototype with the logo removed
  (tools/fleet_prototype.py). All names, numbers, depots and routes in it are sample data.
- No results, metrics, testimonials or user testing: the app is designed and prototyped, not shipped.
  Every product claim below was checked against the prototype's own code and copy.
- Design scope only: the client's developers build the app. Said once, in "Ready for handoff".
"""

# name: (alt text, what the image shows)
SCREENS = {
    "fleet-signin": "Driver app sign-in screen on a phone: a Driver ID field filled in with DRV-12, the hint that the ID is on the registration SMS, a Send code button and a link to call the fleet desk",
    "fleet-jobs": "Driver app home screen: a greeting for the driver, a search field for town, customer or TRP number, the My truck only filter and a list of available jobs with collection windows and distances",
    "fleet-job": "Driver app job details for a Germiston to Mbombela job: status Claimed and Synced, a next-step card that says start the job when you leave, a six-step progress bar and a Start job button",
    "fleet-driving": "Driver app driving view: a Recording GPS status, an SOS button, the route line and a panel with the customer, delivery window, an On time label, kilometres to go, Navigate and Call buttons and a disabled arrival button",
    "fleet-signoff": "Driver app sign-off screen: the outcome set to Delivered, the receiver's name and company filled in, and the statement the receiver signs, above a Complete delivery button",
    "fleet-history": "Driver app history screen: finished jobs grouped by week, each labelled Delivered, Part delivered or Not delivered, with exception flags such as Arrival away from site and GPS off",
}
WIDTHS = [700, 1400]
PHONE_SIZES = "(max-width: 899px) 64vw, 290px"
VIDEO_DESC = ("Click-through of the driver app prototype: a driver opens a job, claims it, starts it and drives, "
              "then the receiver's name and signature are added and the delivery is completed")


def phone(b, name, eager=False):
    """A real app screen in a plain CSS phone frame (rounded rectangle, thin rule, no notch), on the dark mat."""
    extra = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<figure class="band shot stage reveal"><div class="phone">'
            f'{b.img(name, WIDTHS, 1400, 3030, SCREENS[name], PHONE_SIZES, extra)}</div></figure>')


def hero_video():
    """The hero: a muted click-through of the prototype in the phone frame (main.js plays it while it is
    on screen when motion is allowed, with a Pause button; otherwise it keeps native controls)."""
    return f'''<figure class="band shot shot--hero shot--video stage stage--video reveal" data-video>
          <div class="phone">
            <video muted loop playsinline preload="metadata" controls width="592" height="1280"
                   poster="assets/video/fleet-click-through-poster.webp" aria-label="{VIDEO_DESC}">
              <source src="assets/video/fleet-click-through-1280.mp4" type="video/mp4">
            </video>
          </div>
          <figcaption class="shot__bar">
            <span>Prototype click-through: claim a job, drive, sign off.</span>
            <button class="shot__toggle" type="button" data-video-toggle aria-label="Pause video" hidden>Pause</button>
          </figcaption>
        </figure>'''


def row(b, name, eyebrow, title, body, tags, flip=False):
    tags_html = "".join(f"<li>{t}</li>" for t in tags)
    return f'''
        <article class="cs-row cs-row--phone{' cs-row--flip' if flip else ''}">
          {phone(b, name)}
          <div class="cs-text">
            <p class="eyebrow reveal">{eyebrow}</p>
            <h3 class="section-title reveal">{title}</h3>
            {''.join(f'<p class="reveal">{p}</p>' for p in body)}
            <ul class="out reveal" aria-label="Key elements">{tags_html}</ul>
          </div>
        </article>'''


def page(b):
    path = "work/fleet-driver-app.html"
    proto = "work/fleet-prototype.html"
    title = "Fleet Driver App: Case Study | AX-Channels"
    desc = "How AX-Channels designed a driver app for fleet transport jobs that keeps working without signal and ends every delivery as a signed record."
    jsonld = b.ld(
        {"@type": "CreativeWork", "name": "Fleet driver app case study", "url": f"{b.SITE}/{path}",
         "image": b.og_url(path), "creator": {"@id": f"{b.SITE}/#studio"},
         "about": "Mobile product design for a driver app for the fleet client's fleet transport jobs",
         "copyrightHolder": {"@id": f"{b.SITE}/#studio"}},
        b.crumbs_ld([("Home", ""), ("Work", "work.html"), ("Fleet logistics client", path)]),
    )
    open_proto = f'href="{proto}" target="_blank" rel="noopener"'
    rows = [
        row(b, "fleet-signin", "Sign in", "Sign in with what drivers already have.",
            ["Drivers sign in with the Driver ID from their registration SMS and a 6-digit code sent by text. There are no passwords to forget, and a first-time driver confirms their name.",
             "Every error says what to do next, down to “Call the fleet desk” when the ID is wrong or the account is not active."],
            ["SMS code", "Driver ID", "Recovery paths"]),
        row(b, "fleet-jobs", "Available jobs", "Show the jobs that fit, not every job.",
            ["The list counts the jobs that fit the driver’s truck against all open jobs. Jobs whose window has passed drop to the bottom.",
             "While a driver holds a job, the list collapses to one line, so the current job stays the focus."],
            ["Truck filter", "Search by town or TRP", "Pull to refresh"], flip=True),
        row(b, "fleet-job", "Job details", "Lead with the next step, explain any blocks.",
            ["A step count (“Step 3 of 6”) and a next-step card sit at the top of every job.",
             "If a job can’t be claimed, the screen says why in plain words: the job needs a different truck, the window has passed, or the driver must finish their current job first."],
            ["6-step progress", "Plain-word blocks", "Site notes and contact"]),
        row(b, "fleet-driving", "Driving view", "Fewer controls while the truck is moving.",
            ["While the truck is moving, only SOS, Navigate and arrival work. Arrival is a deliberate swipe.",
             "Confirming arrival away from the site asks for a reason instead of blocking the driver."],
            ["Moving mode", "Swipe to arrive", "GPS status"], flip=True),
        row(b, "fleet-signoff", "Sign-off", "Make the receiver’s signature mean something.",
            ["The driver picks the outcome first (delivered, part delivered or not delivered) and the form changes to match.",
             "The receiver signs under a statement the app writes, with the quantity, goods, weight and job number. A half-finished sign-off is saved on the phone and comes back."],
            ["Outcome first", "Signed statement", "Photos", "Draft saved"]),
        row(b, "fleet-history", "History", "Turn finished jobs into records that can’t change.",
            ["Finished jobs are read-only. Each week shows its jobs, exceptions and kilometres recorded.",
             "Flags mark the records that need a second look: GPS off, arrival away from site and sync pending."],
            ["Read-only", "Weekly summary", "Exception flags"], flip=True),
    ]
    road = [
        ("Offline first", "The app tells drivers what is saved and what is waiting (“2 updates are saved on this phone and will send when signal is back”) instead of failing silently."),
        ("Safe while moving", "Moving mode cuts the screen down to three actions. Everything else waits until the truck is parked."),
        ("Errors that say what to do", "“No signal. Move to better signal, then try again.” Every error names the fix or the person to call."),
        ("Proof that holds up", "Signature, receiver name and company, photos, GPS distance against the planned distance, and times for claimed, started, arrived and finished."),
        ("Safety one tap away", "SOS is on every job screen. It calls 112, SAPS or an ambulance, and shares the last known location with the fleet desk."),
        ("Words in one place", "Every word a driver reads lives in one strings file, ready for translation into other South African languages."),
    ]
    road_html = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in road)
    questions = [
        ("Finding work", "What can I take?", "Jobs are filtered to the driver’s truck, with the collection window and distance up front."),
        ("Claiming", "Is this job mine?", "Claiming reserves it. One job at a time, so no two drivers take the same load."),
        ("Driving", "Am I on time?", "Destination, delivery window and an on time, at risk or late status at a glance."),
        ("Delivering", "Did it arrive in full?", "Delivered, part delivered or not delivered, each with the record it needs."),
        ("Trouble", "What if something goes wrong?", "No signal, GPS off, the wrong site or an emergency, each with a clear way through."),
    ]
    questions_html = "".join(
        f'\n          <li class="reveal" style="--d: {i}"><span class="step-no">{i + 1:02d}</span><p class="step-cat">{c}</p><h3>{q}</h3><p>{p}</p></li>'
        for i, (c, q, p) in enumerate(questions))
    preload = '\n  <link rel="preload" as="image" href="assets/video/fleet-click-through-poster.webp" fetchpriority="high">'
    html = b.head(title, desc, "page", preload, path=path, jsonld=jsonld) + b.tabs("work", False) + f'''
  <main id="main">
    <!-- ============ HERO ============ -->
    <section class="page-hero" aria-labelledby="case-title">
      <div class="container">
        <nav class="crumbs reveal" aria-label="Breadcrumb" style="margin-bottom: 24px">
          <ol><li><a href="index.html">Home</a></li> <li><a href="work.html">Work</a></li> <li aria-current="page">Fleet logistics client</li></ol>
        </nav>
        <div class="section-head">
          <p class="eyebrow reveal">Client project · Mobile product design · Logistics</p>
          <h1 class="page-title reveal" id="case-title" data-fit>{b.esc_lines(["Driver app.", "Know what’s next."], 1)}</h1>
          <div class="section-aside reveal">
            <p class="lede">A driver app for Fleet logistics client. Drivers find, claim and finish transport jobs, and every delivery ends as a signed, read-only record, even on roads with no signal.</p>
            <a class="btn btn--line" {open_proto}>Open the interactive prototype {b.NE}<span class="sr-only"> (opens in a new tab)</span></a>
          </div>
        </div>
        <!-- OWNER: confirm Year (2026?), Platform (Android-first?) and screen count (9 = labelled screens in the prototype, not its sheets). Client OK with a public prototype? -->
        <dl class="toolset cs-meta reveal">
          <div><dt>Client</dt><dd>Fleet logistics client</dd></div>
          <div><dt>Year</dt><dd>2026</dd></div>
          <div><dt>Product</dt><dd>Driver app for fleet transport jobs</dd></div>
          <div><dt>Platform</dt><dd>Mobile app</dd></div>
          <div><dt>Our role</dt><dd>UX, UI and interaction design</dd></div>
          <div><dt>Deliverables</dt><dd>Interactive prototype (9 screens, 13 driver scenarios), user flows, UI design</dd></div>
          <div><dt>Services</dt><dd><a href="mobile-app-design.html">Mobile App Design</a>, <a href="ui-ux-design.html">UI/UX &amp; Product Design</a></dd></div>
          <div><dt>Status</dt><dd>Design and prototype delivered for development. Sample data; client branding removed.</dd></div>
        </dl>
        {hero_video()}
      </div>
    </section>

    <!-- ============ OVERVIEW ============ -->
    <section class="section" aria-labelledby="overview-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Overview</p>
          <h2 class="section-title reveal" id="overview-title" data-fit>{b.esc_lines(["A delivery isn’t done", "when the truck arrives.", "It’s done when", "it’s on record."], 2)}</h2>
        </div>
        <div class="story-cols">
          <p class="reveal">Fleet logistics client moves goods for customers across the country, from agri co-ops to building suppliers and beverage distribution centres. Drivers work from a shared list of jobs. Before, the paperwork trailed the truck: who took which job, when it left, whether it arrived, and what the receiver actually signed for.</p>
          <p class="reveal" style="--d: 1">We designed the app around one idea: the driver should always know the next step, and the business should end up with proof it can trust. That had to work in real conditions, with weak signal, a moving truck, a receiver in a hurry and a load that doesn’t always arrive in full.</p>
        </div>
      </div>
    </section>

    <!-- ============ THE QUESTIONS ============ -->
    <section class="section panel paper" aria-labelledby="questions-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">The challenge</p>
          <h2 class="section-title reveal" id="questions-title" data-fit>{b.esc_lines(["Designed around the questions", "drivers ask on the job."], 1)}</h2>
          <div class="section-aside reveal"><p class="lede">Every part of the app answers one question a driver asks between the depot and the receiver.</p></div>
        </div>
        <ol class="steps steps--out">{questions_html}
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
          <li class="card reveal" style="--d: 0"><span class="card__no">01</span><h3>One job, one next step</h3><p>Every job moves through six steps: open, claimed, on the road, at site, sign-off and done. The job screen always leads with the next thing to do.</p></li>
          <li class="card paper reveal" style="--d: 1"><span class="card__no">02</span><h3>Works without signal</h3><p>Starting, arriving, sign-off and photos save on the phone and send when signal is back. Claiming is the one action that waits for signal, on purpose, so two drivers can’t take the same job.</p></li>
          <li class="card reveal" style="--d: 2"><span class="card__no">03</span><h3>Every exception leaves a reason</h3><p>GPS off, arriving away from the site, a part or failed delivery: the driver picks a reason, and the fleet desk sees it on the record.</p></li>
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

    <!-- ============ THE ROAD ============ -->
    <section class="section panel paper" aria-labelledby="road-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Designing for the road</p>
          <h2 class="section-title reveal" id="road-title" data-fit>{b.esc_lines(["Built for the cab,", "not the office."], 1)}</h2>
          <div class="section-aside reveal"><p class="lede">A driver uses the app in a truck, on a rural road, with a receiver waiting. Every screen was checked against those conditions.</p></div>
        </div>
        <ul class="includes reveal" aria-label="How the app works on the road">{road_html}</ul>
      </div>
    </section>

    <!-- ============ VISUAL LANGUAGE ============ -->
    <section class="section" aria-labelledby="visual-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Visual language</p>
          <h2 class="section-title reveal" id="visual-title" data-fit>{b.esc_lines(["Quiet screens,", "loud status."], 1)}</h2>
        </div>
        <div class="story-cols cs-visual">
            <p class="reveal">A near-neutral interface with light and dark themes, set in Inter. Colour is saved for status, so drivers can read it at a glance and in sunlight: green for synced and on time, amber for at risk and exceptions, red for failures and SOS, and blue for information. Nothing else is coloured.</p>
            <p class="reveal" style="--d: 1">Touch targets are large and contrast is high, for gloves, glare and a phone in a mount. One component set runs through the whole app: chips, sheets, status dots and the step bar.</p>
        </div>
        <ul class="out reveal" aria-label="Key elements" style="margin-top: 24px"><li>Colour only for status</li><li>Light and dark themes</li><li>One component set</li></ul>
      </div>
    </section>

    <!-- ============ WHERE IT STANDS ============ -->
    <section class="section panel paper" aria-labelledby="status-title">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow reveal">Where it stands</p>
          <h2 class="section-title reveal" id="status-title" data-fit>{b.esc_lines(["A clickable prototype,", "ready for the developers."], 1)}</h2>
          <div class="section-aside reveal">
            <p class="lede">The app exists as an interactive prototype that runs on sample data. To switch between the 13 situations, tap the version number on the welcome screen five times to open “App versions”.</p>
            <a class="btn" {open_proto}>Open the interactive prototype {b.NE}<span class="sr-only"> (opens in a new tab)</span></a>
          </div>
        </div>
        <!-- TODO: add real outcomes here once available (driver testing, launch, client feedback). Do not add estimated metrics. -->
        <ul class="includes reveal" aria-label="What the prototype covers">
          <li><h3>End-to-end journey</h3><p>Sign in, claim, start, drive, arrive, sign off and check history, all clickable.</p></li>
          <li><h3>13 scenarios to explore</h3><p>An “App versions” panel opens the app as a new driver, on a quiet day, with no signal, mid-sign-off and more.</p></li>
          <li><h3>Edge cases designed</h3><p>A job taken by another driver, a window that has passed, the wrong truck, blocked GPS and a suspended account.</p></li>
          <li><h3>Ready for handoff</h3><p>AX-Channels designed the app; the client’s developers build it. Flows, screens, states and copy are defined for them.</p></li>
        </ul>
        <div class="btn-row" style="margin-top: 40px">
          <a class="btn" {open_proto}>Open the prototype {b.NE}<span class="sr-only"> (opens in a new tab)</span></a>
          <a class="btn btn--line" href="work.html">Back to work {b.NE}</a>
          <a class="btn btn--line" href="mobile-app-design.html">Mobile App Design {b.NE}</a>
        </div>
      </div>
    </section>
''' + b.contact(headline="Running a fleet or a field team? <i>Let’s design an app your people will actually use.</i>") + b.foot(False)
    return path, b.relocate(html)
