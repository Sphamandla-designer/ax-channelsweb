# AX-Channels® — Website

South African digital design studio. Digital Experiences. Thoughtfully Designed.

Services: website design & development, UI/UX & product design, SaaS & enterprise dashboard systems, mobile application design, branding & graphic design. Nationwide and remote.

Static site, no build step.

```bash
# any static server works, e.g.
python3 -m http.server 8080
```

Then open http://localhost:8080.

## Structure

- `index.html` — homepage (hero, latest achievements, about, selected work, services, client experiences, process, contact with enquiry form)
- `about.html` — about page (who we are, what we do, mission & vision, what sets us apart, how we work, who we work with)
- `work.html` — work page (filterable grid of client projects and the FINOS concept, what every project includes)
- `contact.html` — contact page (enquiry form that opens WhatsApp, WhatsApp/call, email, locations, reviews, social links, what happens next)
- `services.html` — services overview (all five services, "Not sure which you need?" goal finder, process, FAQ)
- Service pages, one per service line:
  - `website-design-development.html`
  - `ui-ux-design.html`
  - `saas-dashboard-design.html`
  - `mobile-app-design.html`
  - `branding-graphic-design.html`
- `work/cmaxx.html`, `work/lash-ramush.html` — client project pages (content in `tools/client_cases.py`). They show title plates until approved screenshots are supplied; see the OWNER comments in the HTML.
- `work/meridian-capital.html`, `work/umoya-mobility.html` — legacy placeholder pages, kept so their URLs still work. They are `noindex, nofollow`, not linked from any page and left out of the sitemap.
- `work/finos.html` — the FINOS case study (content in `tools/finos_case.py`). FINOS is AX-Channels' own product, designed 2025–2026. Its seven laptop mockups (sources in `assets/raw/finos/`, built as `assets/img/finos-*.webp`) are used on this page only; its share image is `assets/img/og/work-finos.jpg`. Results are a TODO comment until there are real ones.
- `work/finos-prototype.html` — the FINOS interactive prototype, published unchanged from the uploaded file. It is self-contained (no third-party requests) and kept out of search via `robots.txt`.
- `sitemap.xml`, `robots.txt` — for search engines

The Services tab opens a mega menu on hover or keyboard focus (desktop), listing the five service pages; clicking it, or tapping it on a phone, opens `services.html`.
- `assets/css/styles.css` — design tokens and components
- `assets/js/main.js` — tab highlight, reveals, title fitting, services stage, work stack, statement, work filters, enquiry form (opens WhatsApp), WhatsApp button
- `assets/fonts/` — self-hosted Inter and Archivo (latin, OFL)
- `DESIGN.md` — the design system
- `assets/img/` — optimised, responsive WebP images (generated, see below)
- `assets/raw/` — full-resolution source photography and masters; never referenced by the pages
- `tools/build-images.py` — builds `assets/img/` from `assets/raw/`
- `tools/build-pages.py` — writes every HTML page and `sitemap.xml` from shared parts (tabs, contact, footer)
- `tools/service_pages.py` — the content of the five service pages
- `tools/pricing.py` — confirmed service pricing, shown on the service pages only (publish exactly as given)
- `tools/client_cases.py` — the CMAXX and Lash Ramush project pages
- `tools/legal_pages.py` — the Privacy Policy and Terms of Service pages (drafts: review before publishing)
- Footer social links: add `(name, url)` pairs to `SOCIAL` in `tools/build-pages.py`; the Social column appears once the list has entries

## Editing pages

The pages are plain HTML and the site needs no build step to run. They are generated, though, so shared parts stay identical everywhere. To change copy, the tabs, the contact section or the footer, edit `tools/build-pages.py` (or `tools/service_pages.py` for a service page) and rebuild:

```bash
python3 tools/build-pages.py
```

Commit the regenerated HTML along with the script.

## SEO

- Every page has a unique title (under 70 characters) and meta description (under 160), a canonical URL, Open Graph and Twitter tags, and one `<h1>`.
- Structured data (JSON-LD):
  - Home: `ProfessionalService` and `WebSite`
  - About and Work: page type and `BreadcrumbList`
  - Each service page: `Service` (with an offer catalogue of what's included), `FAQPage` and `BreadcrumbList`
- Service pages target "<service> in South Africa" searches. Each has a visible breadcrumb, internal links to related work and the other four services, and a five-question FAQ.
- `sitemap.xml` lists every page; `robots.txt` points to it and keeps `assets/raw/` and `standalone-preview/` out of search.
- Canonical URLs, the sitemap and structured data use `SITE = "https://axchannels.co.za"` in `tools/build-pages.py`. Change it there if the site lives on another domain.

## Testimonials

Real client reviews go in `tools/testimonials.py`, copied word for word from Google with the reviewer's name, and tagged with the services they relate to. Then rebuild:

- The home page shows up to six reviews.
- Each service page shows up to three: those tagged for it, or general reviews if none are.
- While the list is empty, no testimonial section appears.

## Claude skills

`.claude/skills/` holds the design and motion skills Claude Code loads for this repository: official GSAP (core, timelines, ScrollTrigger, plugins, performance, utilities), Anthropic's frontend-design and algorithmic-art. See `.claude/skills/README.md` for sources and licences.

## Contact

| Channel | Number | Link |
|---|---|---|
| WhatsApp and calls | 060 102 0774 | `https://wa.me/27601020774`, `tel:+27601020774` |
| Email | hello@axchannels.co.za | `mailto:` |
| Google reviews | 5.0 from 16 reviews (owner, 7 Dec 2026) | Google Business Profile "AX-Channels - Web design Ermelo" |

The number, the WhatsApp link and the locations ("Johannesburg and Ermelo") are set once in `tools/build-pages.py` (`PHONE_TEXT`, `PHONE_CALL`, `WA_BASE`, `LOCATIONS`). The reviews link and the permanent Maps link are `GOOGLE_REVIEWS` and `GOOGLE_MAPS`. The rating and review count shown in the home hero and the reviews section are `GOOGLE_RATING` and `GOOGLE_COUNT`; update them when the profile changes.

Each page ends with the contact section (WhatsApp or call first, then email); the homepage adds an enquiry form that opens WhatsApp with the details filled in. The footer lists the number and email, and a floating "WhatsApp us" button appears after the hero and hides at the contact section.

## Images and performance

Pages are built to load on a slow 3G connection. Every image is exported at a few widths and served with `srcset`/`sizes`, so phones download the small file:

```bash
pip install pillow
python3 tools/build-images.py
```

The script writes `assets/img/<name>-<width>.webp` (WebP, quality 50–62). Textures with film grain get a light smoothing pass, which cuts them by over 90% with no visible loss at display size. To add an image: put the source in `assets/raw/`, add a line to `IMAGES` in the script, run it, and reference the generated files with `srcset`.

Other rules:

- The hero has no photograph: it is the Laminar Channels field drawn live by `assets/js/channels.js`.
- Fonts are self-hosted latin subsets (86 KB together), so pages make no third-party requests.
- Everything below the fold uses `loading="lazy"` and `decoding="async"`; images inside hidden elements are never downloaded.
- The cinematic layer (`assets/js/cinema.js` with GSAP, ScrollTrigger and, on desktop, Lenis) loads only after the page has finished. It is skipped for reduced motion, data saver and 2G. It adds about 50 KB compressed (about 125 KB uncompressed). See `assets/js/vendor/README.md` for versions and licences, and DESIGN.md §8.4 for the effects.
- Measured on a slow-3G phone (400 kbps, 400 ms latency, 4× CPU slowdown) with gzip, as real hosting serves files:
  - LCP is 2.0–3.1 s on every page, CLS 0.00–0.01
  - a full homepage visit with every effect downloads about 0.29 MB (2 MB before the optimisation work)
- Above-the-fold entrances are pure CSS, so hero text paints on the first frame. Only Inter is preloaded.
- Share previews are 1200×630 JPEGs in `assets/img/og/` (rendered by `node assets/art/illustrations/og.js`), because WhatsApp does not reliably show WebP or SVG.

## Design system

The full system is in [`DESIGN.md`](DESIGN.md): a near-black frame with grey paper panels, monochrome UI, Inter set tight with Archivo Expanded for small wide labels, 4px buttons with north-east arrows, one alignment line, and motion that only runs when the visitor allows it.
