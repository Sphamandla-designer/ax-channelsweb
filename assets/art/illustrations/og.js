#!/usr/bin/env node
/* Render the 1200×630 Open Graph share images (JPEG, for WhatsApp and the rest).
   Each is og-template-dark.svg with the AX-Channels® wordmark and the page title
   (titles in og-pages.json, also read by tools/build-pages.py for og:image:alt).
   An entry with "screen" (a capture in assets/raw/captures/) also shows that real
   app screen in a phone frame on the right, and its title wraps narrower.
   Output: assets/img/og/<key>.jpg.   Needs Playwright with Chromium.
   Run from the repository root:  node assets/art/illustrations/og.js  */
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const here = __dirname;
const root = path.resolve(here, '../../..');
const out = path.join(root, 'assets/img/og');
const pages = JSON.parse(fs.readFileSync(path.join(here, 'og-pages.json'), 'utf8'));
const svg = fs.readFileSync(path.join(here, 'src/og-template-dark.svg'), 'utf8');
const font = (f) => 'data:font/woff2;base64,' + fs.readFileSync(path.join(root, 'assets/fonts', f)).toString('base64');
const img = (f) => 'data:image/png;base64,' + fs.readFileSync(path.join(root, 'assets/raw/captures', f)).toString('base64');
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');

const html = (p) => `<!doctype html><meta charset="utf-8"><style>
@font-face { font-family: Inter; src: url(${font('inter-latin.woff2')}) format('woff2'); font-weight: 300 600; }
@font-face { font-family: Archivo; src: url(${font('archivo-latin.woff2')}) format('woff2'); font-weight: 700; font-stretch: 112% 125%; }
html, body { margin: 0; width: 1200px; height: 630px; overflow: hidden; background: #0b0b0c; }
svg { position: absolute; inset: 0; }
svg text { display: none; } /* the template's plain wordmark: replaced by the real one below */
.mark { position: absolute; left: 70px; top: 48px; color: #f2f2f2; font: 700 26px/1 Archivo; font-stretch: 122%; letter-spacing: 0.01em; text-transform: uppercase; }
.mark sup { font-size: 0.45em; vertical-align: 0.9em; margin-left: 2px; }
.kicker { position: absolute; left: 70px; top: 104px; color: #9a9a9e; font: 500 20px/1 Inter; letter-spacing: 0.01em; }
.t { position: absolute; left: 70px; top: 128px; width: ${p.screen ? 640 : 980}px; color: #f2f2f2; font: 500 50px/1.04 Inter; letter-spacing: -0.045em; text-wrap: balance; }
.phone { position: absolute; right: 90px; top: 64px; width: 300px; height: 620px; box-sizing: border-box; overflow: hidden;
  border: 2px solid #3a3a3e; border-bottom: 0; border-radius: 44px 44px 0 0; padding: 10px 10px 0; background: #0b0b0c; }
.phone img { display: block; width: 100%; border-radius: 34px 34px 0 0; }
</style>${svg}${p.screen ? `<div class="phone"><img src="${img(p.screen)}" alt=""></div>` : ''}<p class="mark">AX-Channels<sup>®</sup></p><p class="kicker">${esc(p.kicker)}</p><h1 class="t">${esc(p.title)}</h1>`;

(async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 });
  for (const [key, p] of Object.entries(pages)) {
    await page.setContent(html(p));
    await page.evaluate(() => document.fonts.ready);
    await page.evaluate(() => Promise.all([...document.images].map(i => i.decode())));
    // two lines at most, clear of the lines below: shrink a long title until it fits
    await page.evaluate(() => { const t = document.querySelector('.t'); let s = 50; while (t.offsetHeight > 2.2 * s && s > 36) { s -= 2; t.style.fontSize = s + 'px'; } });
    const file = path.join(out, key + '.jpg');
    await page.screenshot({ path: file, type: 'jpeg', quality: 86 });
    console.log(path.relative(root, file), (fs.statSync(file).size / 1024).toFixed(0) + 'KB');
  }
  await browser.close();
})();
