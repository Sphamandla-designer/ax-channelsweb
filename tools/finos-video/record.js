// FINOS click-through: recorded in slow motion (K x slower) at 2x DPR, retimed by encode.py.
// Usage (site served on :8080): node tools/finos-video/record.js /tmp/finos-frames
const { chromium } = require('playwright');
const fs = require('fs');
const OUT = process.argv[2];
const K = 8; // slow-motion factor
if (!OUT) { console.error('usage: node record.js <empty output folder>'); process.exit(1); }
fs.mkdirSync(OUT, { recursive: true });
if (fs.readdirSync(OUT).length) { console.error(OUT + ' is not empty; pass a new folder'); process.exit(1); }

const CURSOR = `
(() => {
  const add = () => {
    const c = document.createElement('div');
    c.id = '__cur';
    c.innerHTML = '<svg width="26" height="26" viewBox="0 0 26 26"><path d="M4 2 L4 21 L9 16.5 L12.6 24 L16 22.4 L12.5 15 L19 15 Z" fill="#0a0a0a" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>';
    Object.assign(c.style, { position: 'fixed', left: '0', top: '0', zIndex: 2147483647, pointerEvents: 'none', transform: 'translate(900px, 520px)', filter: 'drop-shadow(0 2px 3px rgba(0,0,0,.25))' });
    const ring = document.createElement('div');
    ring.id = '__ring';
    Object.assign(ring.style, { position: 'fixed', left: '0', top: '0', width: '34px', height: '34px', margin: '-17px 0 0 -17px', borderRadius: '50%', border: '2px solid #e0301e', zIndex: 2147483646, pointerEvents: 'none', opacity: '0', transform: 'translate(-100px,-100px) scale(.3)' });
    document.body.append(ring, c);
    addEventListener('mousemove', (e) => { c.style.transform = 'translate(' + (e.clientX - 4) + 'px,' + (e.clientY - 2) + 'px)'; }, true);
    addEventListener('mousedown', (e) => {
      ring.style.transition = 'none'; ring.style.opacity = '1';
      ring.style.transform = 'translate(' + e.clientX + 'px,' + e.clientY + 'px) scale(.3)';
      ring.getBoundingClientRect();
      ring.style.transition = 'transform 420ms cubic-bezier(.2,.7,.2,1), opacity 420ms ease';
      ring.style.transform = 'translate(' + e.clientX + 'px,' + e.clientY + 'px) scale(1.25)'; ring.style.opacity = '0';
    }, true);
  };
  if (document.body) add(); else addEventListener('DOMContentLoaded', add);
})();`;

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage();
  await p.addInitScript(CURSOR);
  await p.goto('http://localhost:8080/work/finos-prototype.html');
  await p.waitForTimeout(1500);
  const cdp = await ctx.newCDPSession(p);
  await cdp.send('Animation.enable');
  await cdp.send('Animation.setPlaybackRate', { playbackRate: 1 / K });

  // capture loop: full 2x screenshots, each stamped with the midpoint of its capture
  let n = 0, rec = false, loop = null; const frames = [];
  const startRec = () => { rec = true; loop = (async () => {
    while (rec) {
      const t0 = Date.now();
      const s = await cdp.send('Page.captureScreenshot', { format: 'png', optimizeForSpeed: true });
      const file = `${OUT}/f${String(n++).padStart(5, '0')}.png`;
      fs.writeFile(file, Buffer.from(s.data, 'base64'), () => {});
      frames.push([file, (t0 + Date.now()) / 2000]);
    }
  })(); };

  let cx = 900, cy = 520;
  const hold = (vs) => p.waitForTimeout(vs * K * 1000);
  const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
  const glide = async (x, y, vs) => {
    const steps = Math.max(6, Math.round(vs * 60)), x0 = cx, y0 = cy;
    for (let i = 1; i <= steps; i++) {
      const t = ease(i / steps);
      await p.mouse.move(x0 + (x - x0) * t, y0 + (y - y0) * t);
      await p.waitForTimeout((vs * K * 1000) / steps);
    }
    cx = x; cy = y;
  };
  const centre = async (loc) => { const bb = await loc.boundingBox(); return [bb.x + bb.width / 2, bb.y + bb.height / 2]; };
  const navItem = (name) => p.locator('nav div').filter({ hasText: new RegExp(name + '\\s*\\d*\\s*$') }).last();
  const clickAt = async () => { await p.mouse.down(); await p.waitForTimeout(40 * K); await p.mouse.up(); };
  const go = async (name, vs = 0.32) => { const [x, y] = await centre(navItem(name)); await glide(x - 40, y, vs); await clickAt(); };

  await p.mouse.move(cx, cy);
  startRec();
  await hold(0.55);                                      // Command Center

  await go('Cash Flow'); await hold(0.7);
  await go('Investments'); await hold(0.2);
  await glide(900, 560, 0.22);                           // onto the holdings table, then glance down it
  for (let i = 0; i < 12; i++) { await p.mouse.wheel(0, 30); await p.waitForTimeout(25 * K); }
  await hold(0.15);
  await go('Risk'); await hold(0.6);

  await go('Ask FINOS'); await hold(0.2);
  const [qx, qy] = await centre(p.getByText('Can I afford a R1.5m property?').first());
  await glide(qx, qy, 0.32); await clickAt();
  await p.waitForTimeout(1700);                          // FINOS analyses (real-time JS)
  await hold(0.55);
  const [ox, oy] = await centre(p.getByRole('button', { name: 'Open Scenario Builder' }));
  await glide(ox, oy, 0.32); await clickAt(); await hold(0.25);

  // Scenario Builder: drag the property value down and watch the forecast recalculate
  const r = await p.evaluate(() => { const e = document.querySelectorAll('input[type=range]')[0], b = e.getBoundingClientRect(); return { x: b.x, y: b.y + b.height / 2, w: b.width, v: (e.value - e.min) / (e.max - e.min) }; });
  const tx = r.x + 9 + (r.w - 18) * r.v;
  await glide(tx, r.y, 0.3);
  await p.mouse.down();
  const steps = 36;
  for (let i = 1; i <= steps; i++) { await p.mouse.move(tx - 150 * ease(i / steps), r.y); await p.waitForTimeout((0.6 * K * 1000) / steps); }
  await p.mouse.up(); cx = tx - 150; await hold(0.3);

  const [dx, dy] = await centre(p.getByRole('button', { name: 'Open Decision Room' }));
  await glide(dx, dy, 0.32); await clickAt(); await hold(0.75);

  await go('Approvals'); await hold(0.25);
  const [ax, ay] = await centre(p.getByRole('button', { name: 'Approve', exact: true }).first());
  await glide(ax, ay, 0.32); await clickAt(); await hold(0.85);

  rec = false; await loop; await p.waitForTimeout(1500);
  fs.writeFileSync(`${OUT}/frames.json`, JSON.stringify(frames));
  console.log('frames', frames.length, 'real s', (frames[frames.length - 1][1] - frames[0][1]).toFixed(1));
  await b.close();
})();
