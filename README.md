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

- `index.html` — homepage (hero, what we design, about, services, selected work, commitment, contact)
- `about.html` — about page (who we are, what we do, mission & vision, what sets us apart, how we work, who we work with)
- `work.html` — work page (filterable project grid with concept previews, what every project includes)
- `assets/css/styles.css` — design tokens and components
- `assets/js/main.js` — header, mobile menu, scroll-spy, reveals, hero carousel, services stage, work filters, WhatsApp button
- `assets/img/` — optimised, responsive WebP images (generated, see below)
- `assets/raw/` — full-resolution source photography and masters; never referenced by the pages
- `tools/build-images.py` — builds `assets/img/` from `assets/raw/`

## Contact

| Channel | Number | Link |
|---|---|---|
| WhatsApp | 060 938 1313 | `https://wa.me/27609381313` |
| Phone calls | 060 102 0774 | `tel:+27601020774` |
| Email | hello@axchannels.co.za | `mailto:` |

Each page ends with the same three contact cards (WhatsApp first), the footer lists all three, and a floating "WhatsApp us" button appears after the hero and hides at the contact section.

## Images and performance

Pages are built to load on a slow 3G connection. Every image is exported at a few widths and served with `srcset`/`sizes`, so phones download the small file:

```bash
pip install pillow
python3 tools/build-images.py
```

The script writes `assets/img/<name>-<width>.webp` (WebP, quality 50–62). Textures with film grain get a light smoothing pass, which cuts them by over 90% with no visible loss at display size. To add an image: put the source in `assets/raw/`, add a line to `IMAGES` in the script, run it, and reference the generated files with `srcset`.

Other rules:

- Only the first hero slide is in the HTML. The other slides and carousel thumbnails load after the page has finished, or on demand when the visitor has data saver on or a 2G connection.
- Everything below the fold uses `loading="lazy"` and `decoding="async"`; images inside hidden elements are never downloaded.
- Measured on Chrome's slow 3G profile (390px phone): the homepage loads in about 8 s instead of 38 s, and a full visit downloads about 0.4 MB instead of 2 MB.

## Design system

| Token | Value |
|---|---|
| Background | `#0a0a0b` and surfaces `#0d0d10` · `#121215` · `#17171b`; one light silver section per page |
| Foreground | `#f5f5f7` |
| Silver | `#c7c9ce` · `#9a9da4` · `#6b6e75` |
| Display font | Archivo (wdth 125, wght 900), uppercase: every H1/H2 is two unbroken lines, scaled to fit |
| Body font | Inter 400–600, 16px base, 1.5 line-height |
| Radius | 20px for every card, image frame and panel; 12px for elements nested inside one; pill for buttons and tags |
| Spacing | 8 · 16 · 24 · 40 · 64 · 96 · 144 |

Layout rules that keep sections consistent:

- Every section opens the same way (`.section-head`): eyebrow, then the heading on the left and a short lede (plus any action) on the right.
- Text is left-aligned throughout.
- Images use one frame (`.band`) with a rounded corner, an index chip and a tag chip.
- Section backgrounds alternate between the dark surfaces, separated by a silver hairline.

Motion respects `prefers-reduced-motion` (reveals render in their final state; carousel and marquee stop).
