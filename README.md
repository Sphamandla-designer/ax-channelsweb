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

- `index.html` — homepage (hero, three selected projects, services with starting prices, how it works in three steps, Google reviews, FAQ, contact with enquiry form). The approach copy lives on `about.html#approach` and the five-step process on `services.html#process`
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
- `work/cmaxx.html` — client project page (content in `tools/client_cases.py`). It shows a title plate until approved screenshots are supplied; see the OWNER comments in the HTML.
- `work/lash-ramush.html` — the driver app case study for Lash Ramush Investment (content in `tools/fleet_case.py`), built on the FINOS page's components and section order. Its hero is a 33-second click-through of the prototype in a CSS phone frame (`assets/video/fleet-click-through-1280.mp4`, 592 × 1280, 0.9 MB, poster `fleet-click-through-poster.webp`); six real screens illustrate the decision rows (masters in `assets/raw/captures/fleet-*.png`, built as `assets/img/fleet-*.webp`); its share image `assets/img/og/work-lash-ramush.jpg` shows the jobs screen. Never show the client's logo, the product's name or the client's abbreviation (in copy, screens, file names or the prototype); the client's full name is fine. Every name, number and route in the screens is sample data. Year, platform and screen count are OWNER comments until confirmed; results are a TODO comment until there are real ones.
- `work/meridian-capital.html`, `work/umoya-mobility.html` — legacy placeholder pages, kept so their URLs still work. They are `noindex, nofollow`, not linked from any page and left out of the sitemap.
- `work/finos.html` — the FINOS case study (content in `tools/finos_case.py`). Its hero is a 10-second click-through of the prototype (`assets/video/finos-click-through-2560.mp4`, 1.8 MB, and a 1280px version for phones, 0.8 MB), recorded with `tools/finos-video/record.js` and `encode.py`. It plays muted while on screen, with a Pause button. With reduced motion or data saver it doesn't autoplay, and the native controls show instead. FINOS is AX-Channels' own product, designed 2025–2026. Six laptop mockups illustrate the feature rows (sources in `assets/raw/finos/`, built as `assets/img/finos-*.webp`; the Investments one also appears in the home slider); its share image is `assets/img/og/work-finos.jpg`. Results are a TODO comment until there are real ones.
- `work/finos-prototype.html` — the FINOS interactive prototype, published as uploaded. The build only adds a `noindex, follow` robots tag, a title, a description, `lang` and the icons (`tag_prototype()`); it is self-contained (no third-party requests).
- `work/fleet-prototype.html` — the driver app prototype, made from the client's exported bundle by `python3 tools/fleet_prototype.py "path/to/exported bundle.html"`. The script removes the client's mark and renames the product and the client's abbreviation everywhere, in the page and in its bundled script (Fleet Driver, DRV-12, Main Depot); it stops if either is still there or the bundle has changed. It also switches on the reviewer build, so tapping "Version 3.0.0" five times opens "App versions" with its 13 situations. `tag_prototype()` then tags its head like FINOS's. It loads its fonts from Google Fonts and its map tiles from CARTO.
- `privacy.html`, `terms.html` — Privacy Policy (POPIA) and Terms of Service (content in `tools/legal_pages.py`; drafts for the owner to review, ideally with a legal adviser)
- `404.html` — custom not-found page. Its links are relative to a `<base href="/">`; on the GitHub Pages preview a small inline script repoints the base at `/ax-channelsweb/`, so it works at any URL on both hosts. Every other page uses relative links; canonical, `og:*`, JSON-LD and sitemap URLs are absolute on `https://axchannels.co.za` (`SITE`).
- `sitemap.xml`, `robots.txt` — for search engines
- `favicon.svg`, `favicon.ico`, `apple-touch-icon.png`, `icon-*.png`, `site.webmanifest` — icons (generated by `tools/build-icons.py`)
- `.htaccess`, `_headers`, `_redirects` — server rules: HTTPS, security headers, caching, compression, 404 (see Going live)

Every page shares one header. The Services tab opens a menu of the five service pages plus "All services"; the Work tab opens a menu of the three case studies plus "All work". Both open on click or tap (and on hover with a mouse), and close with Escape or a click elsewhere.
- `assets/css/styles.css` — design tokens and components
- `assets/js/main.js` — tab highlight, reveals, title fitting, services stage, work stack, statement, work filters, enquiry form (validation, spam traps, opens WhatsApp), WhatsApp button
- `assets/js/consent.js` — cookie banner and Google Analytics 4 (only included when `GA4_ID` is set)
- `assets/fonts/` — self-hosted Inter and Archivo (latin, OFL)
- `DESIGN.md` — the design system
- `assets/img/` — optimised, responsive WebP images (generated, see below)
- `assets/raw/` — full-resolution source photography and masters; never referenced by the pages
- `tools/build-images.py` — builds `assets/img/` from `assets/raw/`
- `tools/build-pages.py` — writes every HTML page and `sitemap.xml` from shared parts (tabs, contact, footer)
- `tools/service_pages.py` — the content of the five service pages
- `tools/pricing.py` — confirmed service pricing, shown on the service pages only (publish exactly as given)
- `tools/client_cases.py` — the CMAXX project page
- `tools/fleet_case.py` — the driver app (Lash Ramush Investment) case study
- `tools/legal_pages.py` — the Privacy Policy and Terms of Service pages (drafts: review before publishing)
- Footer social links: add `(name, url)` pairs to `SOCIAL` in `tools/build-pages.py`; the Social column appears once the list has entries
- Footer documents: the company profile is `assets/docs/ax-channels-company-profile.pdf` (A4, 12 pages), linked from the Documents column in `tools/build-pages.py`. Its source is `tools/company-profile/index.html` (an HTML page-turning book that prints one A4 page per sheet); regenerate the PDF with `NODE_PATH=$(npm root -g) node tools/company-profile/make-pdf.js $PWD/tools/company-profile/index.html $PWD/assets/docs/ax-channels-company-profile.pdf`. Prices and reviews in it are copied from `tools/pricing.py` and `tools/testimonials.py`, so update it when those change. To replace it, keep the file name, or update the link and its size label

## Editing pages

The pages are plain HTML and the site needs no build step to run. They are generated, though, so shared parts stay identical everywhere. To change copy, the tabs, the contact section or the footer, edit `tools/build-pages.py` (or `tools/service_pages.py` for a service page) and rebuild:

```bash
python3 tools/build-pages.py
```

Commit the regenerated HTML along with the script.

Every build ends by listing the `TODO` and `OWNER` comments left in the generated pages. Before merging into `main`, run the check, which exits with an error while any remain:

```bash
python3 tools/build-pages.py --check
```

Project screenshots: a project in `SHOTS` (`tools/build-pages.py`) shows its screenshot once every width exists in `assets/img/` (`<stem>-800.webp` and `<stem>-1600.webp`, 16:10, so 800×500 and 1600×1000). Today that is:

- SkyPro Connect: `assets/img/work-skypro-web-800.webp` and `assets/img/work-skypro-web-1600.webp`
- MP Sikhosana Inc: `assets/img/work-mpsik-web-800.webp` and `assets/img/work-mpsik-web-1600.webp`

On the Website page, MP Sikhosana Inc and SkyPro Connect are left out until then (`needs_shot` in `tools/service_pages.py`), so an empty plate never ships there. Once SkyPro's screenshot exists, it leads the home page's Selected work (`home_work()`), replacing CMAXX. Rebuild with `python3 tools/build-pages.py` after adding the files, and check the alt text in `SHOTS` against the image.

## SEO

- Every page has a unique title (under 70 characters) and meta description (under 160), a canonical URL, Open Graph and Twitter tags, and one `<h1>`.
- Structured data (JSON-LD):
  - Home: `LocalBusiness`/`ProfessionalService` (both locations and the phone), `WebSite` and `FAQPage`
  - About and Work: page type and `BreadcrumbList`
  - Each service page: `Service` (with an offer catalogue of what's included), `FAQPage` and `BreadcrumbList`
- Service pages target "<service> in South Africa" searches. Each has a visible breadcrumb, internal links to related work and the other four services, and a five-question FAQ.
- `sitemap.xml` lists every indexable page with a `<lastmod>` date (the file's last commit, or the build date if it changed); `robots.txt` points to it and keeps `assets/raw/` and `standalone-preview/` out of search. The FINOS prototype and the legacy case pages use a `noindex` robots tag instead, so crawlers can still read it.
- Missing URLs show `404.html` (set in `.htaccess`; Netlify and Cloudflare Pages pick it up by name).
- Canonical URLs, the sitemap and structured data use `SITE = "https://axchannels.co.za"` in `tools/build-pages.py`. Change it there if the site lives on another domain.

## Testimonials

Real client reviews go in `tools/testimonials.py`, copied word for word from Google with the reviewer's name, and tagged with the services they relate to. Then rebuild:

- The home page shows the three Google reviews in `tools/testimonials.py`, in a static grid.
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

- The hero has no photograph: its background is the dotted texture (`contact-dots`, 900/1600px WebP, low fetch priority), shared with the contact section, so it is already cached for the rest of the visit.
- After the page has loaded, `assets/js/dots.js` (about 3 KB) and `assets/js/dots-data.js` (2.4 KB) animate those dots on a canvas. They are skipped for reduced motion. The data comes from `python3 tools/build-dots.py`; rerun it if `assets/raw/contact-dots.jpg` changes.
- Fonts are self-hosted latin subsets (86 KB together), so pages make no third-party requests.
- Everything below the fold uses `loading="lazy"` and `decoding="async"`; images inside hidden elements are never downloaded.
- The cinematic layer (`assets/js/cinema.js` with GSAP, ScrollTrigger and, on desktop, Lenis) loads only after the page has finished. It is skipped for reduced motion, data saver and 2G. It adds about 50 KB compressed (about 125 KB uncompressed). See `assets/js/vendor/README.md` for versions and licences, and DESIGN.md §8.4 for the effects.
- Measured on a slow-3G phone (400 kbps, 400 ms latency, 4× CPU slowdown) with gzip, as real hosting serves files:
  - LCP is 2.0–3.1 s on every page, CLS 0.00–0.01
- Lighthouse (mobile, 7 Dec 2026, local server without gzip or caching, so slightly pessimistic): Performance 86–96, Accessibility 97–100 (100 after the contrast fixes in this release), Best Practices 100, SEO 100 on the home, a service, contact and privacy page. TBT 0 ms, CLS 0. The "text compression" and "cache" warnings disappear on a host that reads `.htaccess` or `_headers`.
  - a full homepage visit with every effect downloads about 0.29 MB (2 MB before the optimisation work)
- Above-the-fold entrances are pure CSS, so hero text paints on the first frame. Only Inter is preloaded.
- Share previews are 1200×630 JPEGs in `assets/img/og/` (rendered by `node assets/art/illustrations/og.js`), because WhatsApp does not reliably show WebP or SVG.

## Going live

Run through this once the site is on its host.

**HTTPS.** The site's address is `https://axchannels.co.za` (no `www`). Three copies of the same rules cover the common hosts:

- `.htaccess` for Apache or LiteSpeed (most South African shared hosting, cPanel):
  - redirects `http://` and `www.` to `https://axchannels.co.za` with a 301
  - sends HSTS (one year) only over HTTPS
  - sets the security headers (`nosniff`, `Referrer-Policy`, `X-Frame-Options`, `Permissions-Policy`)
  - long caching for assets, gzip, and the 404 page
- `_headers` and `_redirects` do the same on Netlify and Cloudflare Pages.
- A one-line script in every page's `<head>` redirects to HTTPS on hosts that read none of these files.

Install an SSL certificate first (Let's Encrypt is free on most hosts). After the HTTPS address works, check it with securityheaders.com and https://www.ssllabs.com/ssltest/. Once HSTS has been on for a while you can submit the domain to hstspreload.org. There is no Content-Security-Policy yet: the inline JSON-LD and the bundled prototype need one written and tested against the real host.

**Analytics (Google Analytics 4).**

1. Create a GA4 property and web data stream for `https://axchannels.co.za` at analytics.google.com.
2. In the stream settings, turn off Google signals and ad personalisation. Under Data retention, choose 14 months.
3. Put the Measurement ID (`G-…`) in `GA4_ID` in `tools/build-pages.py` and run `python3 tools/build-pages.py`.

That one setting adds everything:

- the cookie banner (`assets/js/consent.js`) on every page
- "Cookie settings" in the footer
- the analytics and cookie wording in the Privacy Policy (`privacy.html#cookies`)

Nothing loads and no cookie is set until a visitor chooses "Accept analytics":

- Google Consent Mode v2 starts with everything denied.
- The choice is kept for 12 months.
- Declining after accepting removes the `_ga` cookies.

Contact clicks are sent as `generate_lead` events (`method`: `whatsapp`, `email`, `phone` or `enquiry_form`). In GA4, mark `generate_lead` as a key event. While `GA4_ID` is empty the site has no analytics and no cookies, and the policies say so.

**Search.** Add the site to Google Search Console and submit `https://axchannels.co.za/sitemap.xml`.

**Forms and spam.** The enquiry form never sends or stores anything itself: it checks the fields, then opens WhatsApp with the message filled in. It checks:

- name: 2–80 characters
- project details: 20–1,500 characters, at most two links
- that fields aren't only symbols

Two traps catch bots silently, with no CAPTCHA for real people:

- a hidden honeypot field, `website`
- a minimum of 2.5 seconds on the page

There is no server endpoint to attack, and no API keys or secrets in the front end. Keep it that way: any key added later belongs on a server, not in `assets/js/`.

**Icons.** `python3 tools/build-icons.py` redraws the favicon set from Archivo ("AX" and the red dot). It needs `pip install fonttools brotli` and Playwright for the PNGs.

## Design system

The full system is in [`DESIGN.md`](DESIGN.md): a near-black frame with grey paper panels, monochrome UI, Inter set tight with Archivo Expanded for small wide labels, 4px buttons with north-east arrows, one alignment line, and motion that only runs when the visitor allows it.
