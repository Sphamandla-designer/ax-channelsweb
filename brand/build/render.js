// Renders brand assets with Chromium. Usage: node brand/build/render.js jobs.json
// Each job: { src: "abs path to .svg or .html", out: "abs path .png|.pdf", w, h, scale?, transparent?, pdf? }
//  - .svg sources are drawn to fill w x h (keep the SVG's aspect ratio in w/h)
//  - .png out: w x h CSS px at `scale` (default 1); transparent drops the white page
//  - .pdf out: page size from pdf: { width: "210mm", height: "297mm" }, backgrounds printed
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');

(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  let done = 0;
  for (const j of jobs) {
    const ctx = await browser.newContext({ viewport: { width: Math.round(j.w), height: Math.round(j.h) }, deviceScaleFactor: j.scale || 1 });
    const page = await ctx.newPage();
    if (j.src.endsWith('.svg')) {
      const svg = fs.readFileSync(j.src, 'utf8');
      await page.setContent(`<!doctype html><html><body style="margin:0;background:transparent">
        <img src="data:image/svg+xml;base64,${Buffer.from(svg).toString('base64')}" style="display:block;width:${j.w}px;height:${j.h}px"></body></html>`);
    } else {
      await page.goto(pathToFileURL(j.src).href);
    }
    await page.evaluate(() => document.fonts && document.fonts.ready);
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(j.wait || 60);
    fs.mkdirSync(path.dirname(j.out), { recursive: true });
    if (j.out.endsWith('.pdf')) {
      await page.pdf({ path: j.out, printBackground: true, preferCSSPageSize: true, ...(j.pdf || {}) });
    } else {
      await page.screenshot({ path: j.out, omitBackground: !!j.transparent, fullPage: false, type: j.out.endsWith('.jpg') ? 'jpeg' : 'png', ...(j.out.endsWith('.jpg') ? { quality: 92 } : {}) });
    }
    await ctx.close();
    done++;
  }
  await browser.close();
  console.log(`rendered ${done} files`);
})();
