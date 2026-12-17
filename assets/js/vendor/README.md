# Third-party scripts

Loaded by `assets/js/main.js` only when motion is allowed and the connection
is not slow (no data saver, not 2G), after the page has finished loading.
Copied unchanged from npm.

| File | Package | Licence |
|---|---|---|
| `gsap.min.js`, `ScrollTrigger.min.js`, `Flip.min.js` (Work page only) | gsap 3.15.1 | GreenSock Standard "no charge" licence, free including commercial use: https://gsap.com/standard-license |
| `lenis.min.js` | lenis 1.3.27 (darkroom.engineering) | MIT |

Lenis is used for desktop smooth scrolling because it keeps native scroll, so
the site's `position: sticky` sections keep working.
