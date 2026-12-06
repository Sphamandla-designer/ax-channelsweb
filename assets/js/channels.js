/* AX-Channels® — "Laminar Channels" generative line artwork.
   Philosophy and parameters: assets/art/LAMINAR-CHANNELS.md

   A bundle of carrier lines rides a shared, slowly evolving envelope; the
   bundle pinches and widens without any line crossing another, and a single
   glint travels its length. Seeded, so a page always draws the same piece.

   Hosts: <div data-channels="dark|light" data-seed data-lines data-spread
   data-pinch data-swell data-speed [data-interactive] aria-hidden="true"></div>
   data-interactive (home hero): on a fine pointer the carriers bend away from
   the cursor, fading out over ~120 px, so the bundle parts and closes again.
   The push is monotonic in y, so carriers keep their order and never cross.
   Touch gets no pointer-following.
   Animates only on screens ≥ 900px when motion is allowed and the connection
   is not data saver / 2G; otherwise it draws one still frame. Pauses when off
   screen or in a background tab. */
(() => {
  const hosts = Array.from(document.querySelectorAll('[data-channels]'));
  if (!hosts.length) return;

  const conn = navigator.connection || {};
  const lowData = conn.saveData || /(^|-)2g$/.test(conn.effectiveType || '');
  const animate = !matchMedia('(prefers-reduced-motion: reduce)').matches && !lowData && matchMedia('(min-width: 900px)').matches;
  const TAU = Math.PI * 2;
  const STILL = 12; // the moment in the field used for still frames
  const clamp01 = (v) => Math.min(1, Math.max(0, v));

  // mulberry32: small, fast, reproducible
  const seeded = (a) => () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };

  hosts.forEach((host) => {
    const d = host.dataset;
    const P = {
      seed: +d.seed || 7, lines: +d.lines || 34, spread: +d.spread || 0.55,
      pinch: +d.pinch || 0.6, swell: +d.swell || 0.16, speed: +d.speed || 1,
      light: d.channels === 'light',
    };
    const rnd = seeded(P.seed);
    // pointer parting: target and smoothed (lerp 0.12 per frame) position and strength
    const ptr = { x: 0, y: 0, tx: 0, ty: 0, a: 0, ta: 0 };
    const interactive = animate && 'interactive' in d && matchMedia('(hover: hover) and (pointer: fine)').matches;
    if (interactive) {
      host.addEventListener('pointermove', (e) => {
        const r = host.getBoundingClientRect();
        ptr.tx = e.clientX - r.left; ptr.ty = e.clientY - r.top;
        if (!ptr.ta) { ptr.x = ptr.tx; ptr.y = ptr.ty; }
        ptr.ta = 1;
      });
      host.addEventListener('pointerleave', () => { ptr.ta = 0; });
    }

    // shared envelope: three long harmonics, alternating drift direction
    const env = [0, 1, 2].map((k) => ({
      f: (0.55 + rnd() * 0.6) * (k + 1), p: rnd() * TAU,
      w: (0.045 + rnd() * 0.04) * (k % 2 ? -1 : 1), a: 1 / (k + 1.4),
    }));
    const pin = { f: 0.7 + rnd() * 0.6, p: rnd() * TAU, w: 0.03 };
    const tilt = (rnd() - 0.5) * 0.3; // the cable crosses the frame on a slight diagonal
    const carriers = Array.from({ length: P.lines }, (_, i) => ({
      u: P.lines > 1 ? (i / (P.lines - 1)) * 2 - 1 : 0, // fixed order: lines never cross
      f: 2.5 + rnd() * 4.5, p: rnd() * TAU, a: 0.003 + rnd() * 0.005,
    }));
    const ink = P.light ? '27,27,32' : '242,242,242';
    // the centre carrier carries the signal: its glint is red (DESIGN.md §2.1)
    const sigRGB = (getComputedStyle(document.documentElement).getPropertyValue('--signal-rgb') || '224, 48, 30').replace(/\s/g, '');
    const mid = carriers.reduce((m, c) => (Math.abs(c.u) < Math.abs(m.u) ? c : m), carriers[0]);
    const strength = +d.ink || (P.light ? 0.5 : 1); // data-ink overrides the line strength

    const canvas = document.createElement('canvas');
    canvas.setAttribute('aria-hidden', 'true');
    host.appendChild(canvas);
    const ctx = canvas.getContext('2d');
    let W = 1, H = 1, t = STILL, raf = 0, last = 0, onScreen = false;
    const t0 = performance.now();

    const size = () => {
      const r = host.getBoundingClientRect();
      const dpr = Math.min(window.devicePixelRatio || 1, 1.5);
      W = Math.max(1, r.width); H = Math.max(1, r.height);
      canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
      canvas.style.width = W + 'px'; canvas.style.height = H + 'px';
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };

    const draw = () => {
      ctx.clearRect(0, 0, W, H);
      ctx.lineWidth = 1;
      const steps = Math.max(48, Math.round(W / 12));
      const g0 = ((t * 0.03 * P.speed) % 1.5) - 0.25; // glint position along the cable
      const s1 = clamp01(g0 - 0.14), s2 = clamp01(g0), s3 = clamp01(g0 + 0.14);
      for (const c of carriers) {
        const alpha = (0.08 + 0.5 * Math.pow(1 - Math.abs(c.u), 1.6)) * strength;
        const g = ctx.createLinearGradient(0, 0, W, 0);
        g.addColorStop(0, `rgba(${ink},${alpha * 0.3})`);
        g.addColorStop(s1, `rgba(${ink},${alpha})`);
        g.addColorStop(s2, c === mid ? `rgba(${sigRGB},0.95)` : `rgba(${ink},${Math.min(0.95, alpha * 2.2)})`);
        g.addColorStop(s3, `rgba(${ink},${alpha})`);
        g.addColorStop(1, `rgba(${ink},${alpha * 0.3})`);
        ctx.strokeStyle = g;
        ctx.beginPath();
        for (let s = 0; s <= steps; s++) {
          const x = s / steps;
          let e = 0;
          for (const h of env) e += h.a * Math.sin(h.f * x * Math.PI + h.p + t * h.w * TAU * P.speed);
          const width = P.spread * (1 - P.pinch * 0.5 + P.pinch * 0.5 * Math.sin(pin.f * x * Math.PI + pin.p + t * pin.w * TAU * P.speed));
          const carrier = c.a * Math.sin(c.f * x * TAU + c.p + t * 0.35 * P.speed);
          let y = H * (0.5 + tilt * (x - 0.5) + P.swell * e + c.u * width * 0.5 + carrier);
          if (ptr.a > 0.002) {
            const fx = 1 - Math.abs(x * W - ptr.x) / 120;
            if (fx > 0) { const dy = y - ptr.y; y += ptr.a * fx * fx * 26 * Math.tanh(dy / 22) * Math.exp(-(dy * dy) / 14400); }
          }
          if (s) ctx.lineTo(x * W, y); else ctx.moveTo(x * W, y);
        }
        ctx.stroke();
      }
    };

    const frame = (now) => {
      raf = requestAnimationFrame(frame);
      if (now - last < 33) return; // ~30fps is plenty for a slow field
      last = now;
      t = STILL + (now - t0) / 1000;
      ptr.x += (ptr.tx - ptr.x) * 0.12; ptr.y += (ptr.ty - ptr.y) * 0.12; ptr.a += (ptr.ta - ptr.a) * 0.12;
      draw();
    };
    const run = () => { if (animate && onScreen && !document.hidden && !raf) raf = requestAnimationFrame(frame); };
    const stop = () => { cancelAnimationFrame(raf); raf = 0; };

    size(); draw();
    if ('ResizeObserver' in window) new ResizeObserver(() => { size(); draw(); }).observe(host);
    if (animate && 'IntersectionObserver' in window) {
      new IntersectionObserver(([en]) => { onScreen = en.isIntersecting; if (onScreen) run(); else stop(); }).observe(host);
      document.addEventListener('visibilitychange', () => (document.hidden ? stop() : run()));
    }
  });
})();
