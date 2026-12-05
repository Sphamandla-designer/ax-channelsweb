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
| `--paper` | `#e3e3e3` | Paper panels |
| `--paper2` | `#d2d2d2` | Tags on paper |
| `--paper-ink` | `#1b1b20` | Text and fills on paper |
| `--paper-ink2` | `#55555a` | Secondary text on paper |
| `--paper-rule` | `rgba(27,27,32,.16)` | Hairlines on paper |

Components read role tokens (`--fg`, `--fg2`, `--hair`, `--hair2`,
`--raised`, `--fill`, `--on-fill`, `--mat`, `--focus`). `.paper` flips them,
so the same button, tag or rule works on black and on paper.

Contrast: `#f2f2f2` on `#0a0a0a` 17.7:1 · `#9a9a9e` on `#0a0a0a` 7.1:1 ·
`#1b1b20` on `#e3e3e3` 13.4:1 · `#55555a` on `#e3e3e3` 5.8:1. Keep every
body-size pair above 4.5:1.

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
| Title `<i>` | Upright, dimmed (`#77777c` on black, `--paper-ink2` on paper) | The second clause of a headline |
| Title `<sup>` | Archivo 700 at 118% | Counters such as `(05)` |

Rules: page titles are uppercase 500; inner section titles are light and in
sentence case. Every title is set as unbroken `.ln` lines, and `main.js`
shrinks a title only if a line would overflow. Dim the second clause rather
than adding a subtitle.

The home page uses full-sentence headlines (`.hero__t`, `.home-t`), so they are
set in sentence case and wrap naturally instead of being forced onto `.ln`
lines; uppercase stays for page titles, project names and labels.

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
| ≤ 899 | `--edge` 8, `--line` 16; hero single column (portrait below the text, service list hidden); section heads stack; services show inline images |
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
- **Mega menu** (`.tab-mega` / `.mega`): a white panel matching the tabs, opened from the Services tab.
  - It opens on mouse hover, closes 180ms after the pointer leaves, and a hover bridge spans the 8px gap.
  - It also opens on keyboard focus. Arrow keys move through the services, and Escape closes it and returns focus to the tab.
  - Contents: five rows (tabular index, name, one-line summary, north-east arrow), an "All services" button, and an image card leading to the goal finder.
  - It is hidden below 900px and on touch devices, where the tab simply opens `services.html`.
- **Buttons** (`.btn`): `inline-flex`, `space-between`, `gap 22px`, 44px,
  `0 16px`, `500 .875rem`. Primary is a `--fill` block; `.btn--line` is an
  inset outline that fills on hover. The arrow moves `translate(2px,-2px)`
  over 400ms.
- **Chips** (`.chip`): 44px outlined filters; pressed = filled.
- **Tags** (`.tags li`): 40px, `--raised` fill. **Output tags** (`.out li`): 30px, translucent.
- **Badge** (`.badge`): 999px inverted pill; `.badge--glass` over imagery.
- **Hero** (`.hero__panel`): paper panel, two columns. Text column (label,
  title, lede, buttons, location and services line) and a full-height
  photograph (`.hero-photo`, the stock portrait `hero-sunlit`) that fades in
  from a slight zoom.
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
  - Hero (`.svc-hero`): breadcrumb (`.crumbs`), service label, page title, lede, a WhatsApp primary button with a pre-filled message, and proof points (`.proof`); the service image on the right.
  - Chapter links (`.chapters`): a dark translucent holder on the tabs' row (below it under 1280px). It is hidden over the hero; the current chapter is a `--text` fill; a 2px bar shows reading progress. It replaces the "Start a project" button there.
  - Process (`.steps--out`): five steps, each with output tags.
  - FAQ (`.acc`): 80px rows with a tabular index, a light question in `--mute` (`--text` and `translateX(8px)` when hovered or open) and a 44px ± disc that fills and rotates when open.
  - Other services (`.link-list`): 76px rows with a north-east arrow.
- **Services overview** (`services.html`): service cards (`.svc-card`) alternating dark and paper, each with tags, "Explore service" and "Ask on WhatsApp"; a goal finder (`.goal-list`) mapping what a visitor wants to achieve to a service.
- **Latest achievements** (`.achieve` / `.stats`): an eyebrow and four figures
  on the same rule grid as the About section's "What you can expect" (`.why`):
  a `--fg` top rule that draws in, `--hair` column dividers, large tabular
  numbers with the unit in `#77777c`, and a `--fg2` label. Figures count up
  once when first in view (`[data-stats]`, motion only). Used on the homepage
  and the About page. Figures are owner-supplied (`ACHIEVEMENTS` in
  `tools/build-pages.py`); publish exactly as given.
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
- **Client reviews** (`.rv`, `reviews_block()`): the "Client experiences"
  section on the homepage, About page and service pages. A spotlight quote
  (orange stars, light 300-weight quote, reviewer) beside a list of
  reviewers built as tabs with a 2px progress bar. With motion it advances
  every 8 seconds, pauses on hover or focus and off-screen, and has a
  Pause/Play button; stars pop in and the quote rises from a blur. Arrow,
  Home and End keys move between reviewers. Without JS every review is shown.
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
  Errors use `aria-invalid` and a `.field__err` message linked by
  `aria-describedby`, and focus moves to the first invalid field. On submit
  it opens WhatsApp with the details filled in; it never sends or stores
  anything itself. Three columns, two under 900px, one under 600px.
- **Footer** (`.foot`): uppercase name block, three link columns (44px
  targets, `--mute` → `--text`), then `.strip--foot`.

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
- Hero: the portrait is revealed by `clip-path` from the bottom (1500ms) and
  the plate rises after 500ms.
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
| **Aperture** | An image opens from a thin vertical slit (the "channel") to its frame; the photo settles from 118% | Home hero portrait, About hero, service page heroes | CSS keyframes with fill `backwards` (above the fold, no wait for JS) |
| **Pull-back** | A photo starts full width and settles into its frame as it scrolls in | Home studio photo (`data-cine="pull"`) | ScrollTrigger scrub |
| **Push** | A photo drifts and settles inside its frame while it passes | About photos (`data-cine="push"`) | ScrollTrigger scrub |
| **Hero pull-away** | The hero panel scales to 94% while the portrait pushes in and the text recedes | Home hero | ScrollTrigger scrub |
| **Film strip** | Selected work pins and slides sideways; each mockup turns to face the camera as it arrives | Home, desktop ≥ 1100px | ScrollTrigger pin + `containerAnimation` (`ease: "none"`) |
| **Colour arrival** | Service photos arrive in black and white and flood into colour | Home services stage | CSS `filter: grayscale()` (the one filter animation allowed: a single element at a time) |
| **End credits** | Contact rows draw their lines and rise one after another | Contact on every page | CSS, when the list enters |
| **Cut** | Pages change with a quick fade-out and a clip-in from the top | Every page | CSS cross-document view transitions; the tabs stay still |
| **Hero drift** | The service photo pushes in and drifts as you scroll away | Service page heroes | ScrollTrigger scrub |
| **Deck** | Service cards stack; each covered card recedes to 93% as the next lands | Services overview, desktop | CSS sticky + ScrollTrigger scrub |
| **Held process** | The process is pinned while a 2px line draws across the steps and each step lights as it is reached | Service pages and overview, desktop | ScrollTrigger pin + timeline |
| **Cursor preview** | A photo of the matching service follows the cursor over the goal finder | Services overview, fine pointers | `gsap.quickTo` |
| **Portrait push** | The About hero portrait pushes in as you scroll away | About | ScrollTrigger scrub |
| **Focus list** | "Five things" is pinned while a line draws across it; one point at a time lights up and the previous one steps back | About (`.steps--focus`), desktop | ScrollTrigger pin + timeline |
| **Filter flip** | Filtering glides remaining cards to their new places; leaving cards fade and shrink, entering cards fade in | Work | GSAP Flip, loaded on the Work page only; leaving cards float and are clipped to the grid |
| **FAQ glide** | Answers open by height instead of jumping (user-triggered, so the one height animation allowed) | FAQs | CSS `::details-content` + `interpolate-size`; instant elsewhere |

Smooth scrolling (Lenis) runs only on desktop with a mouse. It keeps native scroll, so the `position: sticky` sections keep working. On phones there is no pinning, no film strip and no smooth scrolling.

**Additions (Dec 2026).**
- *Masked headlines*: `main.js` splits `.hero__t`, `.home-t`, `.interlude__t` and
  `.section-title` (without `data-fit`) into words that rise out of a mask,
  38ms apart, when the heading arrives. The heading keeps an `aria-label`
  with the full text; the word spans are `aria-hidden`.
- *Hero*: the photograph fades in from a slight zoom, then drifts and scales
  as the panel recedes on scroll.
- *Interlude* (`.interlude`, home): a full-bleed city photograph. On desktop
  it is pinned while it opens from a framed inset (`clip-path`) to the full
  screen and the line rises in; on smaller screens it drifts (parallax).
- *Marquee* (`.marquee`, decorative and `aria-hidden`): available but not
  currently used on any page.
- *Project cards*: the picture drifts inside its frame as the card passes.
- *Service rows* (home) and the goal finder: a photo of the service follows
  the cursor (fine pointers only).
- *Panels*: paper panels on the homepage widen into place as they arrive.
- *Scroll progress*: a 2px line across the top of the window.

Everything here runs only with `.motion` (and the cinematic layer only when
it loads); with reduced motion, the site is complete and static.

### 8.5 Generated artwork: "Laminar Channels"

`assets/js/channels.js` (about 2.4KB compressed) draws silver carrier lines that pinch and widen as one bundle without ever crossing: many channels sharing one path. The philosophy and parameters are in `assets/art/LAMINAR-CHANNELS.md`.

- **Hosts:** `<div class="channels-art" data-channels="dark|light" data-seed …>`. They sit in the contact section on every page (silver on black, seed 11) and in the home hero's right column (ink on paper, seed 3), masked so they fade out under the text.
- **Behaviour:** seeded, so a page always draws the same piece. It animates at about 30fps on screens ≥ 900px only while visible, and sleeps in background tabs. Phones, reduced motion, data saver and 2G get a single still frame.
- **Share images:** `assets/img/og.jpg` (1200×630) is rendered from the same artwork with the headline. Service pages share a JPEG crop of their photo (`og-service-*.jpg`). JPEG is used because WhatsApp does not reliably show WebP previews.

## 9. Accessibility

One `<h1>` per page, every element inside a landmark (the floating WhatsApp button lives in the footer), a skip link. axe-core 4.14 reports no violations (WCAG 2.2 AA plus best practices) on all nine pages at desktop and phone sizes. Links whose name needs more context keep their visible words first and add the rest as screen-reader-only text. Focus is a 2px outline at 3px
offset (`#fff` on black, `#000` on paper and in the tabs). Every control is
at least 44×44. Decorative glyphs are `aria-hidden`; links that open a new
tab say so to screen readers. The animated statement keeps its full text in
`aria-label`.

---

## 10. Do / Don't

**Do:** put content on `--black` with paper panels for emphasis; use `.btn`
with an arrow; start every section on `--line`; gate motion behind
`.motion`; let photography carry the colour.

**Don't:** add an accent colour, gradient or glow; use pill-shaped buttons;
add a third typeface; set a page title in sentence case or an inner section
title in uppercase; cap content in a centred container; add a light theme.
