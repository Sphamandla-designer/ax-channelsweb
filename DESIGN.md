# DESIGN.md — AX-Channels® design system

The system the site uses now, adapted from the Sphamandla Xaba portfolio
design system. Everything lives in `assets/css/styles.css`; behaviour is in
`assets/js/main.js`. Where the code and this file disagree, the code wins.
Update this file when you change the code.

---

## 1. Principles

1. **A black frame with grey paper.** The page is near-black (`--black`).
   Featured content sits on light grey paper panels (`.panel.paper`) inset
   by `--edge` from the viewport.
2. **Monochrome only.** Black, white and greys in the UI: no accent colour
   (one exception: review star ratings use orange `#dc520a`, `.stars--rate`),
   gradients or glows. Colour comes only from photography, which shows the
   work and the people, not the interface.
3. **One tight neo-grotesk.** Inter for everything, set tight. Archivo
   Expanded is the only second voice, used small, wide and uppercase: the
   plate, the strip, the brand tab and title counters.
4. **Small rectangles, north-east arrows.** Controls are 4px-radius
   rectangles with an arrow that nudges up and to the right on hover.
   Pills are for badges only.
5. **One alignment line.** Every section is full-bleed on `--line`. Content
   starts where the tabs start and ends the same distance from the right.
6. **Evidence over decoration.** Project visuals are labelled "Concept
   preview" until real mockups exist; no invented metrics.
7. **Motion is an enhancement.** It runs only under `html.motion` (set in
   `<head>` unless the visitor prefers reduced motion) and animates only
   `transform`, `opacity` and `clip-path`. Without JS every page is static
   and complete.

---

## 2. Colour

| Token | Value | Role |
| --- | --- | --- |
| `--black` | `#0a0a0a` | Page canvas, the frame |
| `--card` | `#161618` | Dark cards and work panels |
| `--card2` | `#202023` | Raised dark surface, tags on black |
| `--rule` | `#2e2e31` | Hairlines on black |
| `--rule2` | `#46464a` | Outlines (secondary buttons, chips, contact rows) |
| `--text` | `#f2f2f2` | Text on black; primary button fill on black |
| `--mute` | `#9a9a9e` | Secondary text on black |
| `--dim` | `#7b7b7f` | Unlit words in the statement |
| `--paper` | `#f4f4f3` | White panels ("paper") |
| `--paper2` | `#e4e4e4` | Tags on paper; the grey panel behind light illustrations |
| `--signal-ink` | `#a3190d` | Deep red for display headings on white (7:1) |
| `--paper-ink` | `#1b1b20` | Text and fills on paper |
| `--paper-ink2` | `#55555a` | Secondary text on paper |
| `--paper-rule` | `rgba(27,27,32,.16)` | Hairlines on paper |

Components read role tokens (`--fg`, `--fg2`, `--hair`, `--hair2`,
`--raised`, `--fill`, `--on-fill`, `--mat`, `--focus`). `.paper` flips them,
so the same button, tag or rule works on black and on paper.

Contrast: `#f2f2f2` on `#0a0a0a` 17.7:1 · `#9a9a9e` on `#0a0a0a` 7.1:1 ·
`#1b1b20` on `#f4f4f3` 15.6:1 · `#55555a` on `#f4f4f3` 6.8:1. Keep every
body-size pair above 4.5:1.

### 2.1 Signal red

| Token | Value | Role |
| --- | --- | --- |
| `--signal` | `#e0301e` (`--signal-rgb: 224, 48, 30`) | The signal: what to act on, what proves the work, where you are, what is live |
| `--signal-deep` | `#b8200f` | Hover and pressed state of a red fill |
| `--signal-text` | `#e4402d` | The signal as heading-accent text on the dark ground (4.78:1 on `#0a0a0a`, so it passes even when `data-fit` shrinks a heading) |

The studio's idea is many carriers sharing one channel. Red is the signal
travelling through it. It is the only colour on the site, and it is used
heavily, but only on what a visitor should notice first. Every red element
answers one of four questions:

| Question | Where |
| --- | --- |
| **What do I do next?** | Every primary button (`.btn`): WhatsApp, Start a project, enquiry and package buttons. Outlined buttons (`.btn--line`) and row arrows fill red on hover |
| **Can I trust them?** | Star ratings, the hero Google score (`.hx__score`), package prices (`.price__amt`) and the Recommended badge |
| **Where am I?** | The 6px dot on the current tab and chapter, section eyebrow dots, scroll progress, the chapter bar, the held process step and the process gates |
| **What is happening now?** | The preloader line, illustration glints and the centre carrier of the Laminar Channels canvases; text selection |

Rules:
- Body text, headings and decoration are never red. Large figures, prices
  and the rating may be (they pass 3:1 as large text); small text on red is
  always white (`#fff` on `--signal` is 4.5:1).
- Hover on a red fill darkens to `--signal-deep`; it never lightens.
- If an element does not answer one of the four questions, it is not red.

---

## 3. Typography

Both families are self-hosted variable WOFF2 (latin subset, OFL) in
`assets/fonts/`, preloaded, with `font-display: swap`. Body is
`400 1rem/1.5 Inter`, `-0.011em`.

| Style | Spec | Where |
| --- | --- | --- |
| `.title` | `500 clamp(3rem, 1.2rem + 5.6vw, 6.75rem)/0.86`, `-0.07em`, UPPERCASE | Large uppercase titles (testimonials) |
| `.title--hero` | `.title` at `clamp(2.75rem, .5rem + 4.7vw, 5.875rem)` | (no longer used on the home page) |
| `.hero__t` | `500 clamp(2.5rem, .9rem + 4.1vw, 5.25rem)/0.98`, `-0.06em`, sentence case, max 13ch | Home hero headline |
| `.home-t` | `500 clamp(2.25rem, 1.2rem + 3.2vw, 4.5rem)/1.02`, `-0.055em`, sentence case, max 17ch | Home section titles |
| `.page-title` | `500 clamp(2.25rem, 1.2rem + 3.6vw, 4.5rem)/0.92`, `-0.065em`, UPPERCASE | About / Work page titles |
| `.section-title` | `400 clamp(1.75rem, 1.2rem + 1.9vw, 3rem)/1.06`, `-0.045em`, sentence case | Inner-page section titles |
| `.say__t` | `300 clamp(1.75rem, 1rem + 3vw, 3.75rem)/1.13`, centred, balanced | Commitment statement, contact headline |
| `.case-title`, `.work-meta h3` | `500`, `-0.07em`, UPPERCASE | Project names |
| `.service h3`, `.roles h3` | `400`, `-0.05em`, sentence case | Service and audience rows |
| `.lede` | `400 clamp(1.0625rem, 1rem + .4vw, 1.3125rem)/1.4`, `--fg2` | Ledes |
| `.eyebrow` | `600 .8125rem/1.3`, UPPERCASE, `0` tracking, `● (LABEL)` | Every section label |
| Title `<i>` | Upright; signal red on black, grey on white (`#7c7c81` on black, `#6a6a6f` on paper, both at least 4.5:1) | The second clause of a headline |
| Title `<sup>` | Archivo 700 at 118% | Counters such as `(05)` |

Rules: page titles and display headings (`.hx__t`, `.home-t`, `.hp-hero__t`) are
uppercase, 600, tightly tracked. On black the heading is white and its
second clause signal red; on white the heading is deep red (`--signal-ink`)
and its second clause grey. This is the red, white, grey and black look the
owner chose (Dec 2026), and it is the same on every page: `.page-title`
(display size, up to 7rem), `.section-title` and `.home-t` (up to 4.5rem;
3rem inside cards) and the contact headline `.say__t` (up to 3.75rem). Page titles are set as
unbroken `.ln` lines, and `main.js` shrinks a title only if a line would
overflow; the home headlines wrap naturally.

---

## 4. Layout

| Token | Desktop | ≤ 899px |
| --- | --- | --- |
| `--edge` (frame thickness, gap between panels) | `14px` | `8px` |
| `--line` (alignment line) | `34px` | `16px` |
| `--pad` (inside cards) | `clamp(18px, 2.4vw, 34px)` | |
| `--sec` (section rhythm) | `clamp(80px, 11vw, 168px)` | |

- `.container` is `width: 100%; padding-inline: var(--line)` with no max width.
- Inside a `.panel` the container padding is `--line − --edge`, so text stays on the line.
- Consecutive black sections share one `--sec` gap; paper panels keep their own padding.
- `.section-head`: eyebrow on top, title left, `.section-aside` (lede and action) right.

| Width | Change |
| --- | --- |
| ≤ 1199 | Hero columns rebalance |
| ≤ 1099 | Work stack stops being sticky and puts the mockup first; cards stack; values 2 columns; footer 2 columns |
| ≤ 899 | `--edge` 8, `--line` 16; hero single column (channels field below the text, 16:9); section heads stack; service cards put the illustration above the text |
| ≤ 599 | Tabs `0 11px` at 13px, brand tab and "Start a project" hidden; titles `clamp(2.75rem, 16vw, 4.25rem)`; buttons in rows go full width |

---

## 5. Shape & elevation

| Use | Value |
| --- | --- |
| Buttons, chips, tags, media, panels | `4px` (`--r`) |
| Cards, work panels | `6px` (`--r-xl`) |
| Tabs holder / tab | `8px` / `5px` |
| Badges, caption pills, the skip link | `999px` |
| Phone mockups | `24px` with a `5px #000` bezel ring |

Shadows are rare and dark: the tabs (`0 1px 2px rgba(0,0,0,.08), 0 12px 32px -12px rgba(0,0,0,.35)`),
the stacked work panels (`0 -24px 48px -24px #000`) and mockups
(`0 30px 60px -24px rgba(0,0,0,.6)`). Dark surfaces use an inset `--rule`
ring instead of a border. Translucency (`rgba(22,22,26,.82)` + blur 10) is
only for controls floating over imagery: the plate, the trust plate, image
badges and the services caption pill.

---

## 6. Icons

Inline SVG on a 16×16 viewBox, stroke 1.7, round caps and joins,
`currentColor`, 13px inside buttons. The north-east arrow is the signature
glyph; the WhatsApp, scroll and back-to-top glyphs follow the same rules.

---

## 7. Components

- **Tabs** (`.tabs`): white holder fixed at `top/left: --line`, `5px` padding,
  44px tabs in `#6a6a6e`; the current tab is a `--paper-ink` fill with white
  text. A brand tab in Archivo leads. "Start a project" is a primary button
  on the right.
- **Navigation**: one header on every page, home included (`tabs()` in `tools/build-pages.py`):
  Home, About, Services, Work, Contact, then "Start a project" (hidden on service pages, which carry their own).
  Below 600px the brand and the CTA drop out and the five tabs tighten (8px, then 6px at 374px and 4px at 339px) so they fit down to 320px.
- **Mega menus** (`.tab-mega` / `.mega`): white panels matching the tabs, opened from Services and from Work.
  - Click or tap toggles them; mouse hover also opens them on desktop, closing 220ms after the pointer leaves (a hover bridge spans the 8px gap).
  - Arrow Down from the tab moves into the list, arrows move through it, and Escape closes it and returns focus to the tab.
  - Services: the five service pages (index, name, one-line summary, arrow), "All services", and an image card leading to the goal finder.
  - Work: the three case studies (CMAXX WiFi Solutions, Fleet logistics client, FINOS) with their project type, "All work", and a CMAXX mockup card leading to work.html. The legacy Meridian and Umoya pages stay out (noindex).
  - Below 900px a panel drops under the tabs as one scrollable column without the image card.
- **Service names**: one list, `SERVICE_LINKS`, in one order (Website Design & Development, UI/UX & Product Design,
  SaaS & Enterprise Systems, Mobile App Design, Branding & Digital Identity). The nav, footer, enquiry form, home cards
  and service-page headings all use it; only the `<title>` tags keep search phrasing ("SaaS & Dashboard Design", "Branding & Graphic Design").
- **Buttons** (`.btn`): `inline-flex`, `space-between`, `gap 22px`, 44px,
  `0 16px`, `500 .875rem`. Primary is a `--fill` block; `.btn--line` is an
  inset outline that fills on hover. The arrow moves `translate(2px,-2px)`
  over 400ms.
- **Chips** (`.chip`): 44px outlined filters; pressed = filled.
- **Tags** (`.tags li`): 40px, `--raised` fill. **Output tags** (`.out li`): 30px, translucent.
- **Badge** (`.badge`): 999px inverted pill; `.badge--glass` over imagery.
- **Hero** (`.hx`, home): black and full bleed, sized by its content (the
  headline starts a short step below the header). Two layers:
  - *Stage*: the eyebrow ("Digital design & development studio, South
    Africa") and the uppercase display headline (`.hx__t`, 600, up to 7.75rem,
    line-height 0.9, at most 17ch) over the dotted texture
    (`.hx__field--dots`, the same `contact-dots` image as the contact
    section). It sits on the right at 56vw and 55% opacity, masked so it is
    faint behind the words and fades at its edges; under 900px it sits below
    the headline at 120vw. It wipes in from the left with the words and
    drifts on scroll (cinema layer). With motion allowed, `assets/js/dots.js`
    redraws the same dots on a canvas after the page loads and animates
    them (§8). The second clause of the headline is
    signal red, so the sentence reads as claim, then audience.
  - *Index* (`.hx__index`), under a `--rule2` hairline, in three columns
    (5fr / 4fr / 3fr): the lede; the red WhatsApp button and "Explore our
    work" with the reply-time note; and the Google rating (`.hx__rate`): the
    score in red display type, red stars and the review count, linking to the
    reviews. The figures are `GOOGLE_RATING` and `GOOGLE_COUNT` in
    `tools/build-pages.py`; update them there when the profile changes.
  - ≤ 1099px: two columns, with the rating underneath. ≤ 899px: natural
    height, the field sits as a band under the headline, and the index is one
    column.
- **Home page** (`index.html`, `home()` in `tools/build-pages.py`, styles
  under "Home (Dec 2026, simplified)" in `styles.css`). Seven sections, in
  this order (copy doc, 14 Dec 2026): hero, why one studio, services (five,
  one system), selected work, how it works, reviews, FAQ, contact. Rules for this page:
  - Content runs full width on the site's alignment line, like every other
    page: `.hp-wrap` pads by `--line` on black, and by `--line` minus the
    frame inside paper panels and the hero. Sections are `.hp-sec`
    (64–120px vertical rhythm, all spacing on 8px).
  - Signal red is only on primary buttons (`.btn`) and the eyebrow dot.
    Text links (`.hp-link`) are underlined in `--fg`; the score, stars and
    step numbers are `--fg`.
  - Two weights per section: 600 for headings, labels, links and buttons;
    400 for text.
  - One call-to-action label everywhere: "Start a project" (WhatsApp with a
    prefilled message, or `#contact` inside the page). Every call to action
    and the form submit carry `data-cta`; `main.js` pushes
    `{event: "cta_click", cta}` to `window.dataLayer` when it exists.
  - Header: the shared navigation above, with Home as the current tab and the CTA pointing at `#contact`.
  - Hero (`.hx.hp-hero`): eyebrow, H1 (the one-studio promise), one
    sentence, the CTA plus "See how it connects" (`#services`), and a trust
    line (rating, reply time, ownership). The dotted field stays; no slider,
    no figures.
  - Why one studio (`WHY_ONE_STUDIO`, `why_map()`): the heading beside a
    channel diagram where the five services (`WHY_LANES`) merge into one
    line labelled "One studio" (decorative, aria-hidden; one left-to-right
    wipe on entry, static under reduced motion), then the three points as
    unnumbered ruled rows (`.why-row`) on the same 5:7 grid.
  - Services: "Five services, one system": the stacked service cards
    (`service_card()`) in the site-wide order (Branding, Website, UI/UX,
    SaaS, Mobile), each with its starting price, problem line and how it
    connects (`SERVICE_PITCH`), and the service illustration.
  - Selected work: three projects, each with a case study (`HOME_WORK`:
    CMAXX, Fleet logistics client, FINOS), on `.work-grid--3` in the paper panel with
    "See all work". The heading is "Selected work."; the intro describes the kind of work (website,
    mobile app UX/UI and SaaS product design for South African businesses)
    without naming projects; the cards name them. The device-mockup gallery
    was removed; `.gal__toggle` and the `[data-gal]` script remain for the
    review rows.
  - How it works: three steps on the channel lines (`channels_svg()`); one
    dot travels a carrier (CSS `offset-path`, still under reduced motion).
    The full five steps live on `services.html#process`.
  - Reviews (`.rvm`): every entry in `tools/testimonials.py` in two rows of
    cards drifting in opposite directions (70s and 80s loops), fading at the
    edges. Cards have 20px corners, orange stars, a large quote mark and an
    initials badge; every third card is inverted (ink with an orange badge).
    "Pause" stops both rows (WCAG 2.2.2); hover or keyboard focus holds a
    row. Each review is read out once (copies are `aria-hidden`). With reduced
    motion the cards form a static grid. All are 5-star Google reviews.
  - Hero title: three lines from 600px up (its size follows the viewport
    width); four on phones, to stay legible.
  - FAQ (`.hp-faq__row`): native `<details>`, plus FAQPage JSON-LD.
    Answers use only confirmed facts (prices from `tools/pricing.py`, terms
    from `terms.html`) and name the service areas for local search. For a
    fact that is not confirmed yet, `confirm()` shows a visible
    "[CONFIRM: …]" mark.
  - Contact: name, "What do you need?", project (20–1,500 characters), then
    the optional business name; the button is "Continue in WhatsApp". The
    floating WhatsApp button hides over the contact section and the footer.
- **Page heroes** (`.page-hero`, every inner page): the home hero's
  structure. Eyebrow, the display title across the page, then a `--rule2`
  hairline and an index row: the intro (5fr) and the actions (7fr); one
  column at ≤ 899px.
- **Team** (`.team`, About hero): a dark text panel ("The people behind
  AX-Channels.") beside the red stage (`.team__stage`, a radial signal-red to
  near-black gradient) holding the team cutout (`about-team`, transparent
  background kept, `ALPHA` in `build-images.py`). The stage takes the image's
  own ratio (1239:1077) so nothing is cropped on desktop; on phones it sits
  above the text at 4:5, cropped from the sides with the faces kept.
- **Contact dots** (`.contact__dots`): the owner's dotted texture
  (`contact-dots`) behind the contact section on every page and the Contact
  page hero, at the right edge, faded with a radial mask and kept clear of the
  form text.
- **Service cards** (`.svc-cards > .svc-card`, `service_card()` in
  `tools/service_pages.py`): number, starting price, title, description,
  included tags, "Explore service" and the service illustration; alternate
  cards are paper; on desktop they stack like a deck. Used on the services
  overview and for "What we do" on the home page (with the home copy).
- **Strip** (`.strip`): 62px band, Archivo 700 `.6875rem` at 122% in
  `--mute`, first item in `--text`, "Scroll down" with an 18px round glyph.
  Repeated at the foot of the page.
- **Cards** (`.card`): `--card2` or paper, 6px radius, large tabular numeral.
- **Services stage**: sticky media frame with story bars (2px tracks),
  a caption pill with a tabular counter, and scrolling service panels.
- **Work stack** (`.case`): sticky panels (`top: line + tabs + i·14px`)
  that stack as you scroll; dark or paper; uppercase name, year badge,
  output tags, facts, a primary button, and a mockup on a media mat.
- **Statement** (`.say__t`): words light from `--dim` to `--fg` as you scroll.
- **Contact rows** (`.talk .row`): 76px rows of label, value and action;
  the value underlines from the left on hover. WhatsApp first.
- **Floating WhatsApp** (`.wa-fab`): a primary button with the tabs shadow,
  shown after the hero and hidden at the contact section.
- **Service pages** (`body.svc`):
  - Sections, in order: hero, overview, what's included (paper), process, who it's for / what you receive, why AX-Channels, related work (paper), FAQ, other services, contact.
  - Hero (`.svc-hero`), the same design as the home hero:
    - `.svc-hero__stage` holds the breadcrumb (`.crumbs`), the `● (SERVICE 0N / 05)` eyebrow and the uppercase title. Its second clause is red.
    - The service's line illustration (`.svc-hero__art`) sits on the right at 44% width. It is masked into the black and never crosses the rule.
    - Below the `--rule2` rule is the `.hx__index` row:
      - the lede
      - the WhatsApp and "See what's included" buttons, with the reply-time note (`.hx__note`)
      - the Google rating (`hero_rating()`)
    - Under 900px everything stacks and the illustration follows the title. The title is capped at 100% so `data-fit` can shrink long names such as "Mobile application".
  - Chapter links (`.chapters`): a dark translucent holder on the tabs' row (below it under 1280px). It is hidden over the hero; the current chapter is a `--text` fill; a 2px bar shows reading progress. It replaces the "Start a project" button there.
  - Process (`.steps--out`): five steps, each with output tags.
  - FAQ (`.acc`): 80px rows with a tabular index, a light question in `--mute` (`--text` and `translateX(8px)` when hovered or open) and a 44px ± disc that fills and rotates when open.
  - Other services (`.link-list`): 76px rows with a north-east arrow.
- **Services overview** (`services.html`): service cards (`.svc-card`) alternating dark and paper, each with tags, "Explore service" and "Ask on WhatsApp"; a goal finder (`.goal-list`) mapping what a visitor wants to achieve to a service.
- **Project card** (`.work-card`, `project_card()` in `tools/build-pages.py`):
  an `article` tile (`--card`, or `#f2f2f2` on paper) with an inset media
  frame, then a badge ("Client project" / "Independent concept") and a
  category label, the uppercase name, the scope, an optional description and,
  when a case page exists, a "Read case study" line button pinned to the
  bottom so cards in a row align. On hover the card lifts and the image
  scales slightly. Used on the homepage, the Work page and service pages.
- **Title plate** (`.case-visual--plate`): a dark mat (radial gradient with a
  faint vertical grid) and one short uppercase Archivo label. It stands in for
  screenshots the site does not have yet and never imitates a screen.
  `.case-visual--wide` is the 21:9 (4:3 under 900px) version on case pages.
  Replace a plate with `.case-visual--shot` once real, approved screens exist.
- **Client reviews** (`.rvm`, `reviews_section()` in `tools/build-pages.py`): the homepage and About show
  every review as the moving rows with a pause button (described under the homepage above). A service page
  shows its three picks (`REVIEW_PICKS`) once each as a static grid (`.rvm--grid` / `.rvm__grid`, same
  `.rvm__card`), with the rating and no motion or pause button. Where it follows another paper panel, the two
  are separated by `--edge`.
- **Pricing cards** (`.prices` / `.card.price`): on service pages only, in a
  `#pricing` section after "What's included". Three cards: name, amount
  (`.price__amt`, tabular, inherits the card's ink), a dashed list
  (`.price__list`) and an "Ask about …" WhatsApp button. The recommended
  package is the inverted `.card.paper.price--rec` with a "Recommended"
  badge. "R8,999+" displays as "From R8,999". An optional `.price__note`
  follows the cards. Figures live in `tools/pricing.py` and are published
  exactly as confirmed.
- **Contact page** (`contact.html`): page hero, then the enquiry form beside a
  sticky details list (`.contact-details`: WhatsApp or call, email,
  locations, reviews, social), then the process and client reviews.
- **Enquiry form** (`.enquiry`, `form[data-wa-form]`): the homepage contact
  section and the Contact page. Name and project are required; business is optional; service is
  a select. Fields are 44px minimum, `--card2` fill, `--rule2` border.
  The project field has a hint (`.field__hint`).
  - **Rules** come from `data-min` and the `data-msg-*` messages:
    - name: 2–80 characters
    - project: 20–1,500 characters, two links at most
    - neither may be only symbols
  - **Errors** use `aria-invalid` and a `.field__err` message linked by
    `aria-describedby`. The message stays empty until there is an error, so
    screen readers don't read hidden text. Errors are re-checked on blur, a
    `role="status"` line announces the result, and focus moves to the first
    invalid field. Error text is `--err` (`#ff6a58` on black, `--signal-ink`
    on paper).
  - **Spam:** a `.field--trap` honeypot (`website`, off-screen, `aria-hidden`,
    `tabindex="-1"`) and a 2.5-second minimum on the page. A bot that trips
    either sees "Opening WhatsApp…" and nothing happens.
  - **Submit** opens WhatsApp with the details filled in and dispatches
    `ax:lead` for analytics. The form never sends or stores anything itself.
  - Three columns, two under 900px, one under 600px.
- **Footer** (`.foot`): uppercase name block, link columns for Explore,
  Services, Contact, Documents and Social (44px targets, `--mute` → `--text`;
  the company profile link `.foot__doc` carries its format and size in
  `.foot__meta` beneath it), then `.strip--foot`. The legal line links
  Privacy and Terms, plus a "Cookie settings" text button
  (`.foot__cookie`, `[data-consent-open]`) when analytics is on.
- **Cookie banner** (`.consent`, `assets/js/consent.js`): only when `GA4_ID`
  is set.
  - Layout: a `#141416` panel fixed bottom-left on the alignment line, 440px wide; full width on
    phones.
  - Content: a `●` uppercase title, one sentence linking to
    `privacy.html#cookies`, and two equal buttons. "Accept analytics" is the
    red `.btn`; "Decline" is `.btn--line`, so both choices weigh the same.
  - Motion: it slides up on open. The floating WhatsApp button hides while
    it is open (`.has-consent`).
  - It opens on the first visit and from "Cookie settings". Escape closes it
    only once a choice exists.
- **Case study video** (`.shot--video`, `[data-video]`, FINOS hero): a
  muted, looping 16:10 screen recording.
  - It sits in a `#141416` band with a caption bar: a red `●`, the
    "Prototype click-through" label, and an underlined "Pause"/"Play" text
    button with an accessible name of "Pause video"/"Play video".
  - It plays only while at least 35% of it is on screen.
  - With reduced motion, data saver or no JS it doesn't autoplay, and the
    native controls show instead.
  - `<source media>` serves 1280×800 to phones and 2560×1600 elsewhere. The
    WebP poster is preloaded.
  - Keep recordings under 10 seconds, at 60 fps, with a visible cursor and
    click ring, one action per screen.
  - The driver app case study (work/fleet-driver-app.html) is the mobile exception: a 33-second,
    592×1280 portrait take (claim, start, sign off), with no cursor, inside
    the phone frame below (`.stage--video`). The caption bar is the same.
- **Phone frame** (`.phone`, driver app case study): real app screens only,
  never a device mockup.
  - It is a rounded rectangle (38px outer, 31px screen), with a 1px
    `--rule2` border and 7px of `#0e0e0f`. It has no notch, buttons or brand
    chrome.
  - It stands on the dark mat (`.band.stage`), 220–290px wide (64vw on
    phones), and shows the whole screen, because the driving and sign-off
    controls sit at the bottom.
  - In the decision rows (`.cs-row--phone`) the columns are even, 6/6.
  - On a project card (`.case-visual--phone`), the top of the screen rises
    from the plate.
- **Icons**: "AX" in Archivo Expanded Bold with the signal-red dot, white on
  `#0a0a0a`.
  - `favicon.svg` and `favicon.ico` (16/32/48)
  - `apple-touch-icon.png` (180)
  - `icon-192`, `icon-512` and a maskable 512 for `site.webmanifest`
  - Generated by `tools/build-icons.py`; don't hand-edit them.

---

## 8. Motion

| Token | Value |
| --- | --- |
| `--ease` | `cubic-bezier(0.22, 0.8, 0.2, 1)` |
| Colour, fill | `200ms ease` |
| Icon nudge | `400ms var(--ease)` |
| Entrances | `900ms` opacity / `1100–1200ms` transform, 80ms stagger (`--d`) |

- `.reveal` elements fade and rise 22px once, via IntersectionObserver.
- Titles rise line by line (`.ln > span` from `110%`, second line +110ms).
- Hero: the headline words rise in as the preloader lifts (§8.7). The
  channels field is uncovered from left to right (`hx-draw`, 1800ms), and
  the index follows it in.
- Services: slides cross by `clip-path`; story bars fill with reading progress.
- Work stack: a covered panel scales down up to 5%; mockups tilt toward the pointer.
- One `requestAnimationFrame` scroll loop drives everything scroll-linked.
- `prefers-reduced-motion: reduce` removes all animation and transition.

---

### 8.4 Cinematic layer

`assets/js/cinema.js` adds camera language on top of the base motion. `main.js` loads it, with GSAP 3.15 and ScrollTrigger (and Lenis on desktop), only:

- after the page has loaded, so first paint and LCP are unchanged;
- when the visitor allows motion;
- when the connection is not data saver or 2G.

When it runs it adds `html.cinema`. Without it the site is complete.

| Move | What happens | Where | How |
| --- | --- | --- | --- |
| **Aperture** | An image opens from a thin vertical slit (the "channel") to its frame; the photo settles from 118% | Any `.page-hero .band` photo (none at present: heroes now carry illustrations, §8.6) | CSS keyframes with fill `backwards` |
| **Pull-back** | A photo starts full width and settles into its frame as it scrolls in | `data-cine="pull"` (not used at present) | ScrollTrigger scrub |
| **Push** | A photo drifts and settles inside its frame while it passes | About "Where we work" city photo (`data-cine="push"`) | ScrollTrigger scrub |
| **Hero pull-away** | The headline lifts and dims to 30%, the field sinks behind it and the index dims to 40% as the hero leaves | Home hero (`.hx`) | ScrollTrigger scrub |
| **Film strip** | Selected work pins and slides sideways; each mockup turns to face the camera as it arrives | Home, desktop ≥ 1100px | ScrollTrigger pin + `containerAnimation` (`ease: "none"`) |
| **Colour arrival** | Service photos arrive in black and white and flood into colour | Home services stage | CSS `filter: grayscale()` (the one filter animation allowed: a single element at a time) |
| **End credits** | Contact rows draw their lines and rise one after another | Contact on every page | CSS, when the list enters |
| **Cut** | Pages change with a quick fade-out and a clip-in from the top | Every page | CSS cross-document view transitions; the tabs stay still |
| **Deck** | Service cards stack; each covered card recedes to 93% as the next lands | Services overview, desktop | CSS sticky + ScrollTrigger scrub |
| **Held process** | The process is pinned while a 2px line draws across the steps and each step lights as it is reached | Service pages and overview, desktop | ScrollTrigger pin + timeline |
| **Cursor preview** | The matching `svc-*` illustration follows the cursor over the goal finder | Services overview, fine pointers | `gsap.quickTo` |
| **Focus list** | "Five things" is pinned while a line draws across it; one point at a time lights up and the previous one steps back | About (`.steps--focus`), desktop | ScrollTrigger pin + timeline |
| **Filter flip** | Filtering glides remaining cards to their new places; leaving cards fade and shrink, entering cards fade in | Work | GSAP Flip, loaded on the Work page only; leaving cards float and are clipped to the grid |
| **FAQ glide** | Answers open by height instead of jumping (user-triggered, so the one height animation allowed) | FAQs | CSS `::details-content` + `interpolate-size`; instant elsewhere |

Smooth scrolling (Lenis) runs only on desktop with a mouse. It keeps native scroll, so the `position: sticky` sections keep working. On phones there is no pinning, no film strip and no smooth scrolling.

**Additions (Dec 2026).**
- *Masked headlines*: `main.js` splits `.hero__t`, `.home-t` and
  `.section-title` (without `data-fit`) into words that rise out of a mask,
  38ms apart, when the heading arrives. The heading keeps an `aria-label`
  with the full text; the word spans are `aria-hidden`.
- *Hero*: the dotted texture wipes in from the left (`hx-draw`) and drifts
  14% on scroll. After the page loads, `dots.js` swaps the image for a canvas
  copy of the same dots (`[data-dots]`, data from `tools/build-dots.py`):
  - A slow wave travels up and to the right (about 7 seconds per cycle).
    Each dot breathes between 70% and 100% of its original size and
    brightness, so it never grows past the picture.
  - On fine pointers, the dots within about two cells of the cursor swell
    and brighten, easing in and out.
  - It pauses off screen and in hidden tabs, and caps DPR at 2.
  - Reduced motion and no-JS keep the still image.
- *Project cards*: the picture drifts inside its frame as the card passes.
- *Goal finder* (services overview): the service's illustration follows the
  cursor (fine pointers only).
- *Panels*: paper panels on the homepage widen into place as they arrive.
- *Scroll progress*: a 2px line across the top of the window.

Everything here runs only with `.motion` (and the cinematic layer only when
it loads); with reduced motion, the site is complete and static.

### 8.5 Generated artwork: "Laminar Channels"

`assets/js/channels.js` (about 2.4KB compressed) draws silver carrier lines that pinch and widen as one bundle without ever crossing: many channels sharing one path. The philosophy and parameters are in `assets/art/LAMINAR-CHANNELS.md`.

- **Hosts:** `<div data-channels="dark|light" data-seed data-lines data-spread data-pinch data-swell data-speed data-ink [data-interactive]>`. The contact section now carries the dotted texture instead (§7, Contact dots). The home hero now uses the dotted texture too, so no page currently hosts a canvas; `channels.js` loads only where a `[data-channels]` host exists and stays available for future use.
- **Pointer parting** (`data-interactive`, home hero): on a fine pointer, carriers within about 120px of the cursor bend away from it, so the bundle parts and closes again when the pointer leaves. The pointer position and the effect's strength are smoothed (lerp 0.12 per frame). The push is `tanh(dy/22) · exp(−dy²/120²)` scaled by the horizontal falloff; it is monotonic in y, so carriers keep their order and never cross. Touch devices get no pointer-following.
- **Behaviour:** seeded, so a page always draws the same piece. It animates at about 30fps on screens ≥ 900px only while visible, and sleeps in background tabs. Phones, reduced motion, data saver and 2G get a single still frame.
- **Share images:** see §8.6.

### 8.6 Line illustrations

Drawn line illustrations in the Laminar Channels language replace the stock photographs. Sources are the owner's files in `assets/art/illustrations/src/` (`<stem>-dark.svg` and `<stem>-light.svg`, 1600×1000; `og-template-dark.svg` 1200×630). The generator that drew them is not in the repository, so `assets/art/illustrations/build.py` post-processes them by rule. Do not hand-edit its output; change the rule and run it again:

```
python3 assets/art/illustrations/build.py
```

**Files.** For each stem, `svg/<stem>.svg` (themeable, inlined by the pages), `svg/<stem>-dark.svg` and `svg/<stem>-light.svg` (fixed colours, for `<img>`: noscript fallbacks, cursor previews and the mega menu). Every file is 23KB or less.

| Stem | Used on |
| --- | --- |
| `about-two-cities` | About hero |
| `process-gates` | About "How we work" (scroll-linked glint) |
| `svc-web`, `svc-ux`, `svc-mobile`, `svc-saas`, `svc-brand` | Service page heroes, service cards (services overview and home "What we do"), goal finder (`-dark`), mega menu (`svc-saas-dark`) |
| `contact-message`, `work-gallery` | Not used at present (the Work and Contact heroes have no visual). Kept, with their motion, for later. |
| `404-frayed` | `404.html` |
| `journal-*` | Not used. Kept for a future journal. |

**Theming.** Strokes and fills are `currentColor` with `stroke-opacity`/`fill-opacity`; the background is transparent; panels are `var(--illo-panel)` and occluding shapes (phone screen, card faces, message bubble) `var(--illo-bg)`. The `svc-brand` palette swatches keep their fixed greys. `.illo-wrap` sets the ink: on black `color: #e8e8ec; --illo-panel: #141416; --illo-bg: var(--black)`, inside `.paper` `color: #0e0e10; --illo-panel: #d8d8d9; --illo-bg: var(--paper)`.

**Hooks** (added by `build.py`; ids are prefixed with the stem, so files never collide):

- `g.ch-bundle[data-order]`: a bundle of carriers, numbered left to right.
- `path.ch`: one carrier. `path.ch-core` is the brightest one in its bundle.
- `.ui`: frame strokes (windows, phone, cards, rings, bubble).
- `line.bar`: text bars and skeleton rows.
- `.dot`: dots.
- `circle.ring[data-gate]`: `process-gates` rings, 0 to 4.
- `text.illo-tx`: labels. Not `.label`, which the site already styles.

**Size rules.** Coordinates are rounded to whole pixels, and each carrier keeps only the points needed to stay within 0.45px of the drawn line (Ramer–Douglas–Peucker). `work-gallery` draws one bundle inside four clip paths, so the bundle is defined once in `<defs>` and reused with `<use>` (233KB → 18KB).

**Art rules applied.** `process-gates`: rings at radius 70 and 82; numbers 34px; names 28px.

**Art rules not applied.** These three need the generator, not a post-process:

- The bright seam where the `about-two-cities` bundles merge.
- The pinch of the `svc-brand` mark.
- The `work-gallery` route through the bottom-left frame.

**Markup.** The generator's `illo(stem, alt, tone, cls, attrs)` writes `<div class="illo-wrap" data-illo="<stem>">`. It holds a `<noscript>` `<img>` of the `-dark` or `-light` file (`tone`) and has `aspect-ratio: 16/10`, so nothing shifts while the drawing loads. Wrappers inside `.illo-band`, the interlude and `.illo-gates` fade out at the left and right edges, because the lines run off the drawing.

- **Decorative** (no `alt`): the wrapper is `aria-hidden="true"`.
- **Meaningful** (`about-two-cities`, `process-gates`): the inline SVG gets `role="img"` and a `<title>`.

`.illo-gates` shows only the band of the drawing that holds the gates (`aspect-ratio: 16/5.4`).

**Motion** (`assets/js/illustrations.js`, no dependencies). `main.js` loads it as soon as a page has a `[data-illo]`, since the drawings are content. It fetches each file once (cached), inlines it and removes the noscript.

All motion needs `html.motion` and no reduced-motion preference. It animates only `transform`, `opacity` and `stroke-dashoffset`, with the site easing (`--ease`). With reduced motion, or without scripts, every drawing is static and complete.

- **Entrance.** Plays once, when 30% of the drawing is in view, in about 2.2s at most. The animations are created paused, so nothing flashes before it starts.
  - `.ui` strokes draw in: 600ms, 60ms apart, compressed for long lists so the total holds.
  - `.bar` elements scale from their left end: 400ms, 30ms apart, starting at 300ms.
  - Bundles draw in `data-order`: core first, then carriers up to 12ms apart, 1.3s each.
  - `.dot` elements fade in last, from 1.5s.

  Bundles use per-path dash-drawing. A clip sweep was not needed: no drawing has more than 55 carriers, and lengths are measured once with `getTotalLength()`. `svc-saas` draws its chart bands bottom to top, so the KPI sparklines come last.
- **Idle loops.** Each starts only after its entrance has finished. Only the most visible loop runs, none runs while the hero canvas is in view, and all pause off screen and in background tabs.

  | Stem | Idle loop |
  | --- | --- |
  | `svc-web` | The hero's channel drifts 40px over 12s; a glint runs the core every 8s |
  | `svc-mobile` | The in-app channel drifts; the first list row pulses |
  | `svc-ux` | A pulse runs screen 1 → 2, then down one branch to screen 3, alternating branches, every 6s |
  | `svc-saas` | A glint runs the top chart band every 8s |
  | `svc-brand` | The mark breathes (scaleY 0.94 over 6s, about its centre); the card's channel drifts |
  | `contact-message` | The typing dots pulse in turn |
  | `404-frayed` | The frayed ends flicker, in random order |

  A drifting bundle that has a clip path moves its lines, not the group, so the clip stays put.
- **Scroll-linked.** Driven by one passive, rAF-throttled scroll listener. Progress runs from 0, when the drawing's top is at 85% of the viewport, to 1, as its middle passes the upper third. Scrubbing back reverses it.
  - `about-two-cities`: the incoming bundles draw toward the merge (0 to 0.6), then the outgoing channel draws out (0.5 to 1).
  - `process-gates`: a glint travels the core. Each ring's opacity rises as the glint passes, and the matching step in `[data-steps]` gets `.is-active`, which draws a 2px rule over it. Other steps are not dimmed, so contrast is unchanged.
  - `work-gallery`: the lines move 30px vertically against the frames.

**Share images.** `node assets/art/illustrations/og.js` renders a 1200×630 JPEG for each page in `og-pages.json` to `assets/img/og/<key>.jpg`. Each image is the template, the AX-Channels® wordmark (Archivo 700, 122%), a kicker and the page title. The page generator reads the same JSON and sets `og:image`, `og:image:alt`, `twitter:image` and `twitter:image:alt`. The key is the page path: `index` → `home`, `work/cmaxx.html` → `work-cmaxx`. Pages without their own image (legal pages, 404, unlisted pages) use `home.jpg`. The images are JPEG because WhatsApp does not reliably show WebP or SVG previews.

### 8.7 Preloader

A black panel with the AX-Channels® wordmark and a 2px track in which the
signal line fills while the page loads, then lifts away (translateY −100%,
900ms, `--ease`).

- **When:** once per browser session, on the first page opened
  (`sessionStorage` `ax-pl`). Moving between pages never replays it.
- **How long:** at least about 0.9s, so it never flashes; it lifts as soon as
  the document is ready (`DOMContentLoaded`, not the full `load`, so slow
  images never hold it) and never stays longer than 3.5s.
- **Reveals:** `main.js` holds the scroll reveals until the panel starts to
  lift (`ax:ready`), so the hero's entrance plays as the page is uncovered.
- **Code:** `PRELOAD_JS` (inline in `<head>`, in `tools/build-pages.py`) adds
  `html.is-loading` and later `.is-loaded`; the markup is the first element
  in `<body>` (`.preloader`, `aria-hidden`). Without scripts or session
  storage it never appears. With reduced motion the line does not animate and
  the panel fades instead of sliding.

## 9. Accessibility

Text meets WCAG AA contrast in every state. Scroll effects dim only large decorative numbers (process steps to 50%) and unlit statement words (`#88888c` on paper, 3:1 as large text); headings and body copy stay at full contrast. One `<h1>` per page, every element inside a landmark (the floating WhatsApp button lives in the footer), a skip link. axe-core 4.14 reports no violations (WCAG 2.2 AA plus best practices) on all 18 pages (every page except the bundled prototype) at 1440, 768 and 390px (December 2026). Links whose name needs more context keep their visible words first and add the rest as screen-reader-only text. Focus is a 2px outline at 3px
offset (`#fff` on black, `#000` on paper and in the tabs). Every control is
at least 44×44. Decorative glyphs are `aria-hidden`; links that open a new
tab say so to screen readers. The animated statement keeps its full text in
`aria-label`.

---

## 10. Do / Don't

**Do:** put content on `--black` with paper panels for emphasis; use `.btn`
with an arrow; start every section on `--line`; gate motion behind
`.motion`; keep red for the four uses in §2.1.

**Don't:** add a second accent colour, or use `--signal` as decoration
or for body text and headings (§2.1); add a gradient or glow; use pill-shaped buttons;
add a third typeface; set a page title or display heading in sentence case; cap content in a centred container; add a light theme.
