/* AX-Channels® — interactions (vanilla, no build step)
   Motion runs only when <html> has .motion (set in <head> unless the visitor
   prefers reduced motion). Without JS every page is static and complete. */
(() => {
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));
  const motion = document.documentElement.classList.contains('motion');
  const io = (cb, opts) => ('IntersectionObserver' in window ? new IntersectionObserver(cb, opts) : null);

  /* ---------- Tabs: on the home page, highlight the tab for the section in view ---------- */
  const keyTabs = $$('.tabs .tab[data-key]');
  if (document.body.classList.contains('home') && keyTabs.length) {
    const keys = keyTabs.map((a) => a.dataset.key);
    const spy = io((entries) => entries.forEach((en) => {
      if (!en.isIntersecting) return;
      const key = keys.includes(en.target.id) ? en.target.id : '';
      keyTabs.forEach((a) => {
        const on = a.dataset.key === key;
        a.classList.toggle('is-active', on);
        if (on) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current');
      });
    }), { rootMargin: '-45% 0px -50% 0px' });
    if (spy) $$('main > section').forEach((s) => spy.observe(s));
  }

  /* ---------- Home header: a Menu disclosure below 900px (links stay inline without JS) ---------- */
  $$('[data-menu]').forEach((btn) => {
    const nav = btn.closest('.tabs');
    const list = document.getElementById(btn.getAttribute('aria-controls'));
    if (!nav || !list) return;
    btn.hidden = false;
    nav.classList.add('has-menu');
    const set = (open) => { nav.classList.toggle('is-open', open); btn.setAttribute('aria-expanded', String(open)); };
    btn.addEventListener('click', () => set(!nav.classList.contains('is-open')));
    list.addEventListener('click', (e) => { if (e.target.closest('a')) set(false); });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && nav.classList.contains('is-open')) { set(false); btn.focus(); }
    });
    document.addEventListener('click', (e) => { if (!nav.contains(e.target)) set(false); });
  });

  /* ---------- Calls to action: every [data-cta] click goes to the analytics data layer, if there is one ---------- */
  document.addEventListener('click', (e) => {
    const el = e.target.closest('[data-cta]');
    if (el && Array.isArray(window.dataLayer)) window.dataLayer.push({ event: 'cta_click', cta: el.dataset.cta });
  });

  // Site root, from this script's own URL (assets/js/main.js), so dynamic loads
  // work from any folder depth (e.g. work/meridian-capital.html)
  const scriptSrc = (document.currentScript && document.currentScript.src) || location.href;
  const base = new URL('../../', scriptSrc).href;
  const ver = scriptSrc.split('?v=')[1] || '';
  window.axBase = base;

  /* ---------- Services menu: a disclosure button
     click / tap / Enter / Space toggle it; hover also opens it on desktop;
     outside click and Escape close it; arrow keys move through the items ---------- */
  $$('[data-mega]').forEach((wrap) => {
    const trigger = $('.tab', wrap); // <button aria-expanded aria-controls>
    const panel = $('.mega', wrap);
    const hover = matchMedia('(hover: hover) and (pointer: fine) and (min-width: 900px)');
    let closeTimer, hoverOpenedAt = 0;
    const isOpen = () => wrap.classList.contains('is-open');
    const setOpen = (open) => {
      clearTimeout(closeTimer);
      wrap.classList.toggle('is-open', open);
      trigger.setAttribute('aria-expanded', String(open));
    };
    trigger.addEventListener('click', () => {
      // a click straight after hover opened the panel should not close it again
      if (isOpen() && Date.now() - hoverOpenedAt < 400) return;
      setOpen(!isOpen());
    });
    wrap.addEventListener('pointerenter', (e) => {
      if (e.pointerType === 'mouse' && hover.matches && !isOpen()) { hoverOpenedAt = Date.now(); setOpen(true); }
    });
    wrap.addEventListener('pointerleave', (e) => {
      if (e.pointerType === 'mouse' && hover.matches) closeTimer = setTimeout(() => setOpen(false), 220);
    });
    wrap.addEventListener('pointerenter', () => clearTimeout(closeTimer));
    document.addEventListener('click', (e) => { if (isOpen() && !wrap.contains(e.target)) setOpen(false); });
    wrap.addEventListener('focusout', (e) => { if (e.relatedTarget && !wrap.contains(e.relatedTarget)) setOpen(false); });
    trigger.addEventListener('keydown', (e) => {
      if (e.key !== 'ArrowDown') return;
      e.preventDefault(); setOpen(true);
      const first = $('.mega__item', panel); if (first) first.focus();
    });
    panel.addEventListener('keydown', (e) => {
      const items = $$('.mega__item', panel);
      const i = items.indexOf(document.activeElement);
      if (e.key === 'ArrowDown' && i > -1) { e.preventDefault(); items[(i + 1) % items.length].focus(); }
      if (e.key === 'ArrowUp' && i > -1) { e.preventDefault(); (i === 0 ? trigger : items[i - 1]).focus(); }
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && isOpen()) {
        setOpen(false);
        if (wrap.contains(document.activeElement) || document.activeElement === document.body) trigger.focus();
      }
    });
  });

  /* ---------- Entrances: fade and rise; titles rise line by line ---------- */
  const reveals = $$('.reveal');
  const revealIO = motion ? io((entries) => entries.forEach((en) => {
    if (en.isIntersecting) { en.target.classList.add('is-in'); revealIO.unobserve(en.target); }
  }), { rootMargin: '0px 0px -8% 0px' }) : null;
  const startReveals = () => reveals.forEach((el) => revealIO.observe(el));
  // behind the preloader, reveals wait until it starts to lift (see PRELOAD_JS in tools/build-pages.py)
  const html = document.documentElement;
  if (revealIO && html.classList.contains('is-loading') && !html.classList.contains('is-loaded')) document.addEventListener('ax:ready', startReveals, { once: true });
  else if (revealIO) startReveals();
  else reveals.forEach((el) => el.classList.add('is-in'));

  /* ---------- Titles: shrink a title only if one of its lines would overflow ---------- */
  const fitEls = $$('[data-fit]');
  const fitOne = (el) => {
    el.classList.remove('is-fitted');
    el.style.removeProperty('--fit-size');
    const avail = el.clientWidth;
    const widest = Math.max(...$$('.ln', el).map((l) => l.scrollWidth));
    if (!avail || !widest || widest <= avail) return;
    el.style.setProperty('--fit-size', Math.floor(parseFloat(getComputedStyle(el).fontSize) * (avail / widest) * 0.98 * 100) / 100 + 'px');
    el.classList.add('is-fitted');
  };
  const fitAll = () => fitEls.forEach(fitOne);
  fitAll();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitAll);
  if ('ResizeObserver' in window) {
    const widths = new WeakMap();
    const ro = new ResizeObserver((entries) => entries.forEach((en) => {
      const w = Math.round(en.contentRect.width);
      if (widths.get(en.target) !== w) { widths.set(en.target, w); fitOne(en.target); }
    }));
    fitEls.forEach((el) => ro.observe(el));
  } else {
    let t; window.addEventListener('resize', () => { clearTimeout(t); t = setTimeout(fitAll, 80); });
  }

  /* ---------- One scroll loop for everything scroll-linked ---------- */
  const onScroll = [];
  let ticking = false;
  const run = () => { ticking = false; onScroll.forEach((fn) => fn()); };
  window.addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(run); } }, { passive: true });
  window.addEventListener('resize', run);

  /* ---------- Services: sticky visual follows the panel in view ---------- */
  const stage = $('[data-services]');
  if (stage) {
    const panels = $$('[data-service]', stage);
    const slides = $$('[data-sv-slide]', stage);
    const bars = $$('.sv-bars i', stage);
    const count = $('[data-sv-count]', stage);
    const label = $('[data-sv-label]', stage);
    const titles = panels.map((p) => $('h3', p).textContent.trim());
    const total = String(panels.length).padStart(2, '0');
    let active = 0;
    stage.classList.add('is-live');

    const setActive = (i) => {
      if (i < 0 || i === active && panels[i].classList.contains('is-active')) return;
      active = i;
      panels.forEach((p, n) => p.classList.toggle('is-active', n === i));
      slides.forEach((s, n) => { s.classList.toggle('is-active', n === i); s.classList.toggle('is-past', n < i); });
      if (count) count.textContent = `${String(i + 1).padStart(2, '0')} / ${total}`;
      if (label) label.textContent = titles[i];
    };
    setActive(0);
    const pio = io((entries) => entries.forEach((en) => { if (en.isIntersecting) setActive(panels.indexOf(en.target)); }), { rootMargin: '-45% 0px -45% 0px' });
    if (pio) panels.forEach((p) => pio.observe(p));

    // story bars: past panels full, the active one fills as you read it
    onScroll.push(() => {
      if (!bars.length || !stage.offsetParent) return;
      const mid = innerHeight / 2;
      const r = panels[active].getBoundingClientRect();
      const local = Math.min(1, Math.max(0, (mid - r.top) / r.height));
      bars.forEach((b, n) => b.style.setProperty('--fill', n < active ? 1 : n === active ? local.toFixed(3) : 0));
      if (motion) slides[active].style.setProperty('--shift', ((0.5 - local) * 24).toFixed(1) + 'px');
    });
  }

  /* ---------- Work stack: covered panels recede; mockups tilt ---------- */
  const cards = $$('.case .case-card');
  if (cards.length && motion) {
    onScroll.push(() => {
      // the cinematic layer turns the stack into a horizontal strip on desktop
      const sticky = innerWidth > 1099 && !document.querySelector('.case-stack.is-strip');
      cards.forEach((card, i) => {
        const next = cards[i + 1];
        if (!sticky || !next) { card.style.setProperty('--stack', 0); return; }
        const a = card.getBoundingClientRect(), b = next.getBoundingClientRect();
        card.style.setProperty('--stack', Math.min(1, Math.max(0, (a.bottom - b.top) / a.height)).toFixed(3));
      });
    });
  }
  if (motion && matchMedia('(hover: hover) and (pointer: fine)').matches) {
    $$('.case-card, .work-card').forEach((card) => {
      const mock = $('.case-visual > div', card);
      if (!mock) return;
      card.addEventListener('pointermove', (e) => {
        const r = card.getBoundingClientRect();
        mock.style.setProperty('--ry', (((e.clientX - r.left) / r.width - 0.5) * 14).toFixed(2) + 'deg');
        mock.style.setProperty('--rx', (-((e.clientY - r.top) / r.height - 0.5) * 8).toFixed(2) + 'deg');
      });
      card.addEventListener('pointerleave', () => { mock.style.setProperty('--ry', '0deg'); mock.style.setProperty('--rx', '0deg'); });
    });
  }

  /* ---------- Statement: words light from dim to text as you scroll ---------- */
  $$('.say__t[data-light]').forEach((el) => {
    if (!motion) return;
    const words = el.textContent.trim().split(/\s+/);
    el.setAttribute('aria-label', el.textContent.trim());
    el.innerHTML = words.map((w) => `<span class="w" aria-hidden="true">${w}</span>`).join(' ');
    const spans = $$('.w', el);
    onScroll.push(() => {
      const r = el.getBoundingClientRect();
      // fully lit once the statement's middle reaches 40% of the viewport
      const p = Math.min(1, Math.max(0, (innerHeight * 0.9 - r.top) / (innerHeight * 0.5 + r.height * 0.5)));
      const lit = Math.round(p * spans.length);
      spans.forEach((s, n) => s.classList.toggle('is-lit', n < lit));
    });
  });

  /* ---------- Work page: category filters ---------- */
  const grid = $('[data-work-grid]');
  const filterBtns = $$('[data-filter]');
  if (grid && filterBtns.length) {
    const workCards = $$('.work-card', grid);
    const empty = $('[data-work-empty]');
    const apply = (cat) => {
      let shown = 0;
      workCards.forEach((c) => {
        const match = cat === 'all' || (c.dataset.cat || '').split(' ').includes(cat);
        c.classList.toggle('is-hidden', !match);
        if (match) { shown++; c.classList.add('is-in'); }
      });
      if (empty) empty.hidden = shown > 0;
      filterBtns.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.filter === cat)));
    };
    filterBtns.forEach((b) => b.addEventListener('click', () => apply(b.dataset.filter)));
    const initial = location.hash.slice(1);
    if (filterBtns.some((b) => b.dataset.filter === initial)) apply(initial);
  }

  /* ---------- Floating WhatsApp control: after the hero, hidden at the contact section ---------- */
  const fab = $('.wa-fab');
  if (fab) {
    // hidden over the contact form and the footer, so it never covers the form button or footer links
    const zones = [$('#contact'), $('footer')].filter(Boolean);
    const inView = new Set();
    const update = () => fab.classList.toggle('is-visible', scrollY > innerHeight * 0.6 && !inView.size);
    const cio = zones.length && io((entries) => {
      entries.forEach((en) => { if (en.isIntersecting) inView.add(en.target); else inView.delete(en.target); });
      update();
    }, { threshold: 0 });
    if (cio) zones.forEach((z) => cio.observe(z));
    onScroll.push(update);
  }

  /* ---------- Service pages: chapter links ---------- */
  const chapters = $('.chapters');
  if (chapters) {
    const links = $$('a', chapters);
    const targets = links.map((a) => $(a.getAttribute('href'))).filter(Boolean);
    const hero = $('.svc-hero');
    const bar = $('.chapters__bar', chapters);
    let heroInView = true;
    const setCurrent = (id) => links.forEach((a) => {
      const on = a.getAttribute('href') === '#' + id;
      a.classList.toggle('is-active', on);
      if (on) {
        a.setAttribute('aria-current', 'location');
        // keep the current chapter visible when the holder scrolls sideways (small screens)
        if (chapters.scrollWidth > chapters.clientWidth) chapters.scrollLeft = a.offsetLeft - 8;
      }
      else a.removeAttribute('aria-current');
    });
    const hio = hero && io(([en]) => { heroInView = en.isIntersecting; chapters.classList.toggle('is-hidden', heroInView); }, { threshold: 0.25 });
    if (hio) hio.observe(hero);
    const cio2 = io((entries) => entries.forEach((en) => { if (en.isIntersecting) setCurrent(en.target.id); }), { rootMargin: '-40% 0px -55% 0px' });
    if (cio2) targets.forEach((t) => cio2.observe(t));
    onScroll.push(() => {
      const max = document.documentElement.scrollHeight - innerHeight;
      if (bar) bar.style.setProperty('--p', max > 0 ? (scrollY / max).toFixed(3) : 0);
    });
  }

  /* ---------- Line illustrations: they are content, so they load straight away (assets/js/illustrations.js decides animate vs still) ---------- */
  if (document.querySelector('[data-illo]')) {
    const s = document.createElement('script'); s.src = base + 'assets/js/illustrations.js?v=' + ver; document.head.appendChild(s);
  }

  /* ---------- Generated line artwork: tiny, loaded after the page; it decides animate vs still ---------- */
  if (document.querySelector('[data-channels]')) {
    const art = () => { const s = document.createElement('script'); s.src = base + 'assets/js/channels.js?v=' + ver; document.head.appendChild(s); };
    if (document.readyState === 'complete') art(); else window.addEventListener('load', art, { once: true });
  }

  /* ---------- Case study video: plays while on screen (motion allowed, not on data saver), with a Pause button ---------- */
  $$('[data-video]').forEach((fig) => {
    const v = $('video', fig), btn = $('[data-video-toggle]', fig);
    const net = navigator.connection || {};
    if (!v || !btn || !motion || net.saveData || !('IntersectionObserver' in window)) return; // keep native controls
    v.removeAttribute('controls');
    btn.hidden = false;
    let held = false;
    const label = () => { btn.textContent = v.paused ? 'Play' : 'Pause'; btn.setAttribute('aria-label', btn.textContent + ' video'); };
    v.addEventListener('play', label); v.addEventListener('pause', label);
    btn.addEventListener('click', () => { if (v.paused) { held = false; v.play().catch(() => {}); } else { held = true; v.pause(); } });
    new IntersectionObserver(([en]) => { if (en.isIntersecting && !held) v.play().catch(label); else v.pause(); }, { threshold: 0.35 }).observe(fig);
  });

  /* ---------- Hero dots: animated on a canvas after the page loads; the image stays as the still version ---------- */
  if (motion && document.querySelector('[data-dots]')) {
    const add = (src, cb) => { const s = document.createElement('script'); s.src = base + src + '?v=' + ver; if (cb) s.onload = cb; document.head.appendChild(s); };
    const dots = () => add('assets/js/dots-data.js', () => add('assets/js/dots.js'));
    if (document.readyState === 'complete') dots(); else window.addEventListener('load', dots, { once: true });
  }

  /* ---------- Cinematic layer: loaded after the page, only where it can run well ---------- */
  const conn = navigator.connection || {};
  const lowData = conn.saveData || /(^|-)2g$/.test(conn.effectiveType || '');
  if (motion && !lowData) {
    const load = (src) => new Promise((resolve, reject) => {
      const s = document.createElement('script');
      s.src = base + src; s.onload = resolve; s.onerror = reject;
      document.head.appendChild(s);
    });
    const smooth = matchMedia('(hover: hover) and (pointer: fine) and (min-width: 1100px)').matches;
    const start = () => load('assets/js/vendor/gsap.min.js')
      .then(() => load('assets/js/vendor/ScrollTrigger.min.js'))
      .then(() => (smooth ? load('assets/js/vendor/lenis.min.js') : null))
      .then(() => load('assets/js/cinema.js?v=' + ver))
      .catch(() => {}); // the site is complete without it
    if (document.readyState === 'complete') start();
    else window.addEventListener('load', start, { once: true });
  }

  /* ---------- Enquiry form: validate, then open WhatsApp with the details filled in ---------- */
  $$('form[data-wa-form]').forEach((form) => {
    // Validation: trimmed values, minimum and maximum lengths, one clear message per field.
    // Spam: a hidden honeypot field people never see, and a minimum time on the page;
    // a bot that trips either gets the same "opening WhatsApp" behaviour, minus WhatsApp.
    const loadedAt = Date.now();
    const required = $$('[required]', form);
    const errFor = (field) => document.getElementById((field.getAttribute('aria-describedby') || '').split(' ')[0]);
    const problem = (f) => {
      const v = f.value.trim();
      const min = +f.dataset.min || 1;
      if (!v) return f.dataset.msgEmpty;
      if (v.length < min) return f.dataset.msgShort;
      if (/^[\W\d_]+$/.test(v)) return f.dataset.msgEmpty;          // only symbols or digits
      if (f.name === 'project' && (v.match(/https?:\/\//g) || []).length > 2) return f.dataset.msgLinks;
      return '';
    };
    const setError = (field, msg) => {
      const err = errFor(field);
      if (msg) field.setAttribute('aria-invalid', 'true'); else field.removeAttribute('aria-invalid');
      if (err) { err.hidden = !msg; err.textContent = msg || ''; } // empty when fine, so screen readers never read a stale error
    };
    required.forEach((f) => {
      f.addEventListener('input', () => { if (f.getAttribute('aria-invalid') && !problem(f)) setError(f, ''); });
      f.addEventListener('blur', () => { if (f.value.trim()) setError(f, problem(f)); });
    });
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const status = $('[data-form-status]', form);
      const trap = form.elements.website;
      if ((trap && trap.value) || Date.now() - loadedAt < 2500) { if (status) status.textContent = 'Opening WhatsApp…'; return; }
      const invalid = required.map((f) => [f, problem(f)]).filter(([, m]) => m);
      required.forEach((f) => setError(f, ''));
      invalid.forEach(([f, m]) => setError(f, m));
      if (invalid.length) {
        if (status) status.textContent = invalid.length === 1 ? 'Please check the highlighted field.' : `Please check the ${invalid.length} highlighted fields.`;
        invalid[0][0].focus();
        return;
      }
      if (status) status.textContent = 'Opening WhatsApp…';
      const v = (name) => (form.elements[name] ? form.elements[name].value.trim().replace(/\s+\n/g, '\n') : '');
      const lines = ["Hi AX-Channels, I'd like to discuss a project.", '', 'Name: ' + v('name')];
      if (v('business')) lines.push('Business: ' + v('business'));
      lines.push('Service: ' + v('service'), '', 'About the project:', v('project'));
      const url = form.dataset.waForm + '?text=' + encodeURIComponent(lines.join('\n'));
      document.dispatchEvent(new CustomEvent('ax:lead', { detail: { service: v('service') } }));
      // No 'noopener' feature: window.open would then return null and hide a blocked popup.
      const win = window.open(url, '_blank');
      if (win) win.opener = null; else window.location.href = url;
    });
  });

  /* ---------- Client reviews: spotlight with a reviewer list (tabs); auto-advances, pausable ---------- */
  $$('[data-reviews]').forEach((rv) => {
    const items = $$('[data-rv-item]', rv);
    const tabs = $$('[data-rv-tab]', rv);
    const pause = $('[data-rv-pause]', rv);
    if (tabs.length < 2) return;
    rv.classList.add('is-live');
    let cur = 0;
    let userPaused = false, hold = false, offscreen = true;
    const show = (i, focus) => {
      cur = (i + items.length) % items.length;
      items.forEach((it, n) => {
        const on = n === cur;
        it.classList.toggle('is-active', on);
        it.toggleAttribute('inert', !on);
      });
      tabs.forEach((t, n) => {
        const on = n === cur;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        const bar = $('.rv__bar i', t);
        if (on && bar) { bar.style.animation = 'none'; void bar.offsetWidth; bar.style.animation = ''; }
      });
      if (focus) tabs[cur].focus();
    };
    tabs.forEach((t, n) => {
      t.addEventListener('click', () => show(n));
      t.addEventListener('keydown', (e) => {
        const k = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
        if (k) { e.preventDefault(); show(cur + k, true); }
        else if (e.key === 'Home') { e.preventDefault(); show(0, true); }
        else if (e.key === 'End') { e.preventDefault(); show(items.length - 1, true); }
      });
      const bar = $('.rv__bar i', t);
      if (bar) bar.addEventListener('animationend', () => { if (n === cur && rv.classList.contains('is-auto')) show(cur + 1); });
    });
    show(0);
    if (!motion || !pause) return;
    rv.classList.add('is-auto');
    pause.hidden = false;
    const sync = () => rv.classList.toggle('is-paused', userPaused || hold || offscreen);
    pause.addEventListener('click', () => {
      userPaused = !userPaused;
      pause.textContent = userPaused ? 'Play' : 'Pause';
      sync();
    });
    rv.addEventListener('pointerenter', () => { hold = true; sync(); });
    rv.addEventListener('pointerleave', () => { hold = false; sync(); });
    rv.addEventListener('focusin', () => { hold = true; sync(); });
    rv.addEventListener('focusout', (e) => { if (!rv.contains(e.relatedTarget)) { hold = false; sync(); } });
    const vis = io((entries) => entries.forEach((en) => { offscreen = !en.isIntersecting; sync(); }), { threshold: 0.3 });
    if (vis) vis.observe(rv); else { offscreen = false; }
    sync();
  });

  /* ---------- Headlines: split into words that rise out of a mask (CSS animates on .is-in) ---------- */
  if (motion) {
    $$('.hero__t, .home-t, .section-title:not([data-fit])').forEach((el) => {
      if (el.classList.contains('is-split')) return;
      const label = el.textContent.replace(/\s+/g, ' ').trim();
      let i = 0;
      const walk = (node) => {
        Array.from(node.childNodes).forEach((n) => {
          if (n.nodeType === 3) {
            const frag = document.createDocumentFragment();
            n.textContent.split(/(\s+)/).forEach((part) => {
              if (!part) return;
              if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(' ')); return; }
              const w = document.createElement('span');
              w.className = 'w';
              w.setAttribute('aria-hidden', 'true');
              const inner = document.createElement('span');
              inner.textContent = part;
              inner.style.setProperty('--i', i++);
              w.appendChild(inner);
              frag.appendChild(w);
            });
            n.replaceWith(frag);
          } else if (n.nodeType === 1 && !n.classList.contains('sr-only')) walk(n);
        });
      };
      walk(el);
      el.setAttribute('aria-label', label);
      el.classList.add('is-split');
      if (!el.classList.contains('reveal')) {
        el.classList.add('reveal');
        if (revealIO) revealIO.observe(el); else el.classList.add('is-in');
      }
    });
  }

  /* ---------- Mockup gallery: the pause button; it also rests while off screen ---------- */
  $$('[data-gal]').forEach((gal) => {
    const btn = $('[data-gal-toggle]', gal);
    let userPaused = false, offscreen = false;
    const sync = () => gal.classList.toggle('is-paused', userPaused || offscreen);
    if (btn) btn.addEventListener('click', () => {
      userPaused = !userPaused;
      btn.setAttribute('aria-pressed', String(userPaused));
      btn.textContent = userPaused ? 'Play' : 'Pause';
      sync();
    });
    const vis = io((entries) => entries.forEach((en) => { offscreen = !en.isIntersecting; sync(); }));
    if (vis) vis.observe(gal);
    // the cards move sideways, so lazy images further along the strip would load late; fetch them as the gallery nears
    const near = io((entries, obs) => { if (entries.some((en) => en.isIntersecting)) { obs.disconnect(); $$('img[loading="lazy"]', gal).forEach((im) => { im.loading = 'eager'; }); } }, { rootMargin: '800px 0px' });
    if (near) near.observe(gal);
  });

  /* ---------- Footer year ---------- */
  const year = $('[data-year]'); if (year) year.textContent = new Date().getFullYear();

  run();
})();
