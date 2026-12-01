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

- `index.html` — homepage (hero panel, about, services, selected work, commitment, contact)
- `about.html` — about page (who we are, what we do, mission & vision, what sets us apart, how we work, who we work with)
- `work.html` — work page (filterable project grid with concept previews, what every project includes)
- `assets/css/styles.css` — design tokens and components
- `assets/js/main.js` — tab highlight, reveals, title fitting, services stage, work stack, statement, work filters, WhatsApp button
- `assets/fonts/` — self-hosted Inter and Archivo (latin, OFL)
- `DESIGN.md` — the design system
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

- The hero is one preloaded portrait (14–60 KB depending on screen).
- Fonts are self-hosted latin subsets (86 KB together), so pages make no third-party requests.
- Everything below the fold uses `loading="lazy"` and `decoding="async"`; images inside hidden elements are never downloaded.
- Measured on Chrome's slow 3G profile (390px phone): the homepage loads in about 5 s (38 s before the optimisation), and a full visit downloads about 0.3 MB (2 MB before).

## Design system

The full system is in [`DESIGN.md`](DESIGN.md): a near-black frame with grey paper panels, monochrome UI, Inter set tight with Archivo Expanded for small wide labels, 4px buttons with north-east arrows, one alignment line, and motion that only runs when the visitor allows it.
