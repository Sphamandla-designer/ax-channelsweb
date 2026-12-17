/* AX-Channels® — line illustrations (DESIGN.md §8.6).
   Inlines assets/art/illustrations/svg/<stem>.svg into each [data-illo] wrapper so
   the drawing takes the section's colours, then, when motion is allowed:
   - entrance, once, at 30% in view: .ui strokes draw (60 ms stagger), .bar scale
     from their left end (30 ms), bundles draw in data-order (core first, carriers
     12 ms apart), .dot fade last; 2.2 s at most;
   - one idle loop per illustration, paused off screen and in background tabs, and
     only one running at a time (none while the live hero canvas is in view);
   - scroll-linked: about-two-cities draws with the scroll, process-gates runs a
     glint through its rings and marks the matching step .is-active (both ways).
   Animates only transform, opacity and stroke-dashoffset. No dependencies.
   With reduced motion the inlined drawing is static and complete. */
(() => {
  const hosts = Array.from(document.querySelectorAll('[data-illo]'));
  if (!hosts.length) return;
  const src = (document.currentScript && document.currentScript.src) || '';
  const ver = src.split('?v=')[1] || '';
  const dir = (window.axBase || '') + 'assets/art/illustrations/svg/';
  const motion = document.documentElement.classList.contains('motion') && !matchMedia('(prefers-reduced-motion: reduce)').matches;
  const ease = getComputedStyle(document.documentElement).getPropertyValue('--ease').trim() || 'cubic-bezier(0.22, 0.8, 0.2, 1)';
  const $$ = (sel, el) => Array.from(el.querySelectorAll(sel));
  const cache = {};
  const used = {};
  const get = (stem) => cache[stem] || (cache[stem] = fetch(dir + stem + '.svg?v=' + ver).then((r) => { if (!r.ok) throw new Error(r.status); return r.text(); }));
  const len = (el) => { try { return Math.ceil(el.getTotalLength()) + 2; } catch (e) { return 0; } };
  const clamp01 = (v) => Math.min(1, Math.max(0, v));

  /* ---- one loop at a time ---- */
  const loops = new Set();
  let heroLive = false;
  // loops are built after the entrance, so their fills never fight it
  const arm = (l) => { if (l.ready) return; l.anims = l.build().filter(Boolean); l.anims.forEach((a) => a.pause()); l.ready = true; pickLoop(); };
  const pickLoop = () => {
    let best = null;
    if (!heroLive && !document.hidden) loops.forEach((l) => { if (l.ready && l.ratio > 0 && (!best || l.ratio > best.ratio)) best = l; });
    loops.forEach((l) => l.anims.forEach((a) => (l === best ? a.play() : a.pause())));
  };
  document.addEventListener('visibilitychange', pickLoop);
  const hero = document.querySelector('[data-channels][data-interactive]');
  if (hero && 'IntersectionObserver' in window) new IntersectionObserver(([en]) => { heroLive = en.isIntersecting; pickLoop(); }).observe(hero);

  /* ---- scroll-linked: one rAF-throttled listener for all ---- */
  const scrubs = [];
  let ticking = false;
  const runScrubs = () => {
    ticking = false;
    const vh = innerHeight;
    scrubs.forEach((s) => {
      const r = s.el.getBoundingClientRect();
      if (r.bottom < -vh || r.top > vh * 2) return;
      // 0 when the drawing's top enters the lower fifth of the screen, 1 when its middle reaches the upper third
      s.fn(clamp01((vh * 0.85 - r.top) / (vh * 0.52 + r.height * 0.5)));
    });
  };
  const onScroll = () => { if (!ticking) { ticking = true; requestAnimationFrame(runScrubs); } };

  /* ---- helpers ---- */
  const dash = (el) => { const L = len(el); el.style.strokeDasharray = L + ' ' + L; return L; };
  const anim = (el, kf, o) => el.animate(kf, Object.assign({ easing: ease, fill: 'backwards' }, o));
  // A drifting bundle moves its own lines, not its clip path (which would move with it)
  const movers = (g) => (g.hasAttribute('clip-path') ? Array.from(g.children) : [g]);
  const glint = (path, every, from = 0, to = 1) => {
    const g = path.cloneNode();
    const L = len(path), seg = Math.round(L * 0.07);
    g.removeAttribute('class');
    g.setAttribute('stroke-opacity', '1');
    g.style.stroke = 'var(--signal, #e0301e)'; // the travelling glint is the signal (DESIGN.md §2.1)
    g.setAttribute('stroke-width', (+path.getAttribute('stroke-width') || 1) + 0.8);
    g.style.strokeDasharray = seg + ' ' + (L * 2);
    g.style.strokeDashoffset = seg - L * from;
    path.after(g);
    return [g, anim(g, [
      { strokeDashoffset: seg - L * from },
      { strokeDashoffset: -L * to, offset: Math.min(0.5, 2600 / every) },
      { strokeDashoffset: -L * to },
    ], { duration: every, iterations: Infinity, easing: 'linear', fill: 'both' })];
  };
  const drift = (els, px, dur, axis = 'X') => els.map((el) => anim(el, [
    { transform: `translate${axis}(${-px / 2}px)` }, { transform: `translate${axis}(${px / 2}px)` },
  ], { duration: dur / 2, direction: 'alternate', iterations: Infinity, easing: 'ease-in-out', fill: 'both' }));
  const pulse = (els, dur, gap) => els.map((el, i) => anim(el, [
    { opacity: 1 }, { opacity: 0.25, offset: 0.25 }, { opacity: 1, offset: 0.5 }, { opacity: 1 },
  ], { duration: dur, delay: i * gap, iterations: Infinity, easing: 'ease-in-out', fill: 'both' }));
  const bundles = (svg) => $$('.ch-bundle', svg).sort((a, b) => a.dataset.order - b.dataset.order);
  const core = (g) => g && g.querySelector('.ch-core');

  /* ---- entrance: returns its length in ms ---- */
  const entrance = (svg, opts) => {
    const all = [];
    const ui = $$('.ui', svg);
    const sUi = Math.min(60, 900 / (ui.length || 1));
    ui.forEach((el, i) => { const L = dash(el); all.push(anim(el, [{ strokeDashoffset: L }, { strokeDashoffset: 0 }], { duration: 600, delay: i * sUi })); });
    const bars = $$('.bar', svg);
    const sBar = Math.min(30, 600 / (bars.length || 1));
    bars.forEach((el, i) => {
      el.style.transformBox = 'fill-box'; el.style.transformOrigin = '0 50%';
      all.push(anim(el, [{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], { duration: 400, delay: 300 + i * sBar }));
    });
    let groups = [];
    if (!opts.noBundles) {
      groups = bundles(svg).map((g) => $$('.ch', g)).filter((p) => p.length);
      const loose = $$('.ch', svg).filter((p) => !groups.some((g) => g.includes(p)));
      if (loose.length) groups.push(opts.byY ? loose.sort((a, b) => b.getBBox().y - a.getBBox().y) : loose);
    }
    const sG = Math.min(220, 500 / (groups.length || 1));
    groups.forEach((paths, gi) => {
      const c = paths.find((p) => p.classList.contains('ch-core'));
      if (c) { paths = [c].concat(paths.filter((p) => p !== c)); }
      const sP = Math.min(12, (opts.byY ? 500 : 240) / paths.length);
      paths.forEach((p, i) => { const L = dash(p); all.push(anim(p, [{ strokeDashoffset: L }, { strokeDashoffset: 0 }], { duration: 1300, delay: 150 + gi * sG + i * sP })); });
    });
    const dots = $$('.dot', svg);
    dots.forEach((el, i) => all.push(anim(el, [{ opacity: 0 }, { opacity: 1 }], { duration: 400, delay: 1500 + Math.min(i * 20, 300) })));
    all.forEach((a) => a.pause());
    return all;
  };

  /* ---- per-illustration idle loops and scroll links ---- */
  const behave = {
    'svc-web': (svg, b) => [].concat(drift(movers(b[1]), 40, 12000), glint(core(b[1]) || core(b[0]), 8000)[1]),
    'svc-mobile': (svg, b) => {
      const row = $$('circle.ui', svg)[0];
      return drift(movers(b[1]), 40, 12000).concat(row ? [anim(row, [{ opacity: 1 }, { opacity: 0.35, offset: 0.5 }, { opacity: 1 }], { duration: 6000, iterations: Infinity, easing: 'ease-in-out', fill: 'both' })] : []);
    },
    'svc-ux': (svg, b) => {
      // a pulse runs screen 1 -> 2, then down one branch to screen 3; the branch alternates each loop
      const [a1, g1] = glint(core(b[0]), 12000, 0, 1);
      const [a2, g2] = glint(core(b[1]), 12000, 0, 1);
      const [a3, g3] = glint(core(b[2]), 12000, 0, 1);
      g1.effect.updateTiming({ duration: 6000 });
      g1.effect.setKeyframes([{ strokeDashoffset: a1.style.strokeDashoffset }, { strokeDashoffset: -len(core(b[0])), offset: 0.25 }, { strokeDashoffset: -len(core(b[0])) }]);
      [[g2, a2, 0], [g3, a3, 6000]].forEach(([g, el, off]) => {
        const L = len(el), seg = parseFloat(el.style.strokeDasharray);
        g.effect.setKeyframes([{ strokeDashoffset: seg }, { strokeDashoffset: seg, offset: (off + 1300) / 12000 }, { strokeDashoffset: -L, offset: (off + 2800) / 12000 }, { strokeDashoffset: -L }]);
      });
      return [g1, g2, g3];
    },
    'svc-saas': (svg) => {
      const top = $$('.ch', svg).filter((p) => p.getBBox().width > 600).sort((a, b) => a.getBBox().y - b.getBBox().y)[0];
      return top ? [glint(top, 8000)[1]] : [];
    },
    'svc-brand': (svg, b) => {
      const box = b[0].getBBox();
      b[0].style.transformBox = 'view-box';
      b[0].style.transformOrigin = `${box.x + box.width / 2}px ${box.y + box.height / 2}px`;
      return [anim(b[0], [{ transform: 'scaleY(1)' }, { transform: 'scaleY(0.94)', offset: 0.5 }, { transform: 'scaleY(1)' }], { duration: 6000, iterations: Infinity, easing: 'ease-in-out', fill: 'both' })]
        .concat(drift(movers(b[1]), 40, 12000));
    },
    'contact-message': (svg) => pulse($$('.dot', svg), 1800, 220),
    '404-frayed': (svg) => $$('.dot', svg).map((el) => anim(el, [{ opacity: 1 }, { opacity: 0.3, offset: 0.5 }, { opacity: 1 }], { duration: 3200 + Math.random() * 2600, delay: Math.random() * 4000, iterations: Infinity, easing: 'ease-in-out', fill: 'both' })),
  };
  const scroll = {
    'about-two-cities': (svg, host, b) => {
      // the two incoming bundles draw toward the merge, then the outgoing channel draws out
      const sets = b.map((g) => $$('.ch', g).map((p) => [p, dash(p)]));
      return (t) => sets.forEach((set, i) => {
        const k = i < sets.length - 1 ? clamp01(t / 0.6) : clamp01((t - 0.5) / 0.5);
        set.forEach(([p, L]) => { p.style.strokeDashoffset = L * (1 - k); });
      });
    },
    'process-gates': (svg, host, b) => {
      const c = core(b[0]);
      const L = len(c), seg = Math.round(L * 0.06);
      const [g] = glint(c, 1e9);
      g.getAnimations().forEach((a) => a.cancel());
      g.style.strokeDasharray = seg + ' ' + L * 2;
      const rings = $$('[data-gate]', svg);
      const box = c.getBBox();
      const steps = host.dataset.steps ? Array.from(document.querySelectorAll(host.dataset.steps + ' > li')) : [];
      if (steps.length) steps[0].parentNode.classList.add('has-gates');
      return (t) => {
        const x = box.x + t * box.width; // the core runs straight across, so length tracks x
        g.style.strokeDashoffset = seg / 2 - t * L;
        let active = -1;
        rings.forEach((r) => {
          const d = Math.abs(x - +r.getAttribute('cx'));
          r.style.opacity = (0.5 + 0.5 * clamp01(1 - d / 150)).toFixed(3);
          if (d < 135) active = +r.dataset.gate;
        });
        steps.forEach((s, i) => s.classList.toggle('is-active', i === active));
      };
    },
    'work-gallery': (svg, host, b) => {
      const els = b.reduce((m, g) => m.concat(movers(g)), []);
      return (t) => els.forEach((el) => { el.style.transform = `translateY(${((0.5 - t) * 30).toFixed(1)}px)`; });
    },
  };

  /* ---- mount ---- */
  const io = 'IntersectionObserver' in window && new IntersectionObserver((entries) => entries.forEach((en) => {
    const h = en.target._illo;
    if (!h) return;
    if (en.intersectionRatio >= 0.3 && h.intro) { const a = h.intro; h.intro = null; a.forEach((x) => x.play()); setTimeout(() => { if (h.loop) arm(h.loop); }, h.introMs); }
    if (h.loop) { h.loop.ratio = en.isIntersecting ? en.intersectionRatio : 0; pickLoop(); }
  }), { threshold: [0, 0.3, 0.6, 1] });

  hosts.forEach((host) => {
    const stem = host.dataset.illo;
    get(stem).then((text) => {
      // a second copy on the page gets its own ids
      const n = used[stem] = (used[stem] || 0) + 1;
      if (n > 1) text = text.replace(new RegExp('(id="|#)' + stem + '-', 'g'), '$1' + stem + '-' + n + '-');
      host.insertAdjacentHTML('beforeend', text);
      const ns = host.querySelector('noscript');
      if (ns) ns.remove();
      const svg = host.querySelector('svg');
      const alt = host.dataset.illoAlt;
      if (alt) {
        const t = document.createElementNS('http://www.w3.org/2000/svg', 'title');
        t.id = 'illo-t-' + stem + '-' + n;
        t.textContent = alt;
        svg.prepend(t);
        svg.setAttribute('role', 'img');
        svg.setAttribute('aria-labelledby', t.id);
      } else svg.setAttribute('aria-hidden', 'true');
      if (!motion || !io) return;

      const b = bundles(svg);
      const h = { intro: null, introMs: 0, loop: null };
      const sc = (host.hasAttribute('data-illo-scroll') || stem === 'work-gallery') && scroll[stem];
      const r = host.getBoundingClientRect();
      if (r.bottom > 0) { // not already scrolled past
        h.intro = entrance(svg, { noBundles: stem === 'about-two-cities', byY: stem === 'svc-saas' });
        h.introMs = h.intro.reduce((m, a) => Math.max(m, a.effect.getComputedTiming().endTime), 0);
      }
      if (sc) { scrubs.push({ el: host, fn: sc(svg, host, b) }); runScrubs(); }
      if (behave[stem]) {
        h.loop = { build: () => behave[stem](svg, b), anims: [], ratio: 0, ready: false };
        loops.add(h.loop);
        if (!h.intro) arm(h.loop);
      }
      host._illo = h;
      io.observe(host);
      if (scrubs.length === 1) { addEventListener('scroll', onScroll, { passive: true }); addEventListener('resize', onScroll); }
    }).catch(() => {
      // network or parse failure: fall back to the static file
      const ns = host.querySelector('noscript');
      if (ns) host.insertAdjacentHTML('beforeend', ns.textContent);
    });
  });
})();
