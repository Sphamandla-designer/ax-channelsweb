/* AX-Channels® — cinematic layer (GSAP + ScrollTrigger, Lenis on desktop)
   main.js loads this only after the page has loaded, when the visitor allows
   motion and is not on data saver or 2G. Everything here is an enhancement:
   without it the site is complete and static.

   Camera grammar (see DESIGN.md §8):
     aperture  — an image opens from a thin vertical slit (CSS, above the fold)
     push      — a photo drifts and settles inside its frame while it passes
     pull      — a photo starts wider than its frame and pulls back into it
     strip     — a pinned horizontal film strip (home: selected work, desktop)
   Only transform, opacity and clip-path are animated. */
(() => {
  const { gsap, ScrollTrigger } = window;
  if (!gsap || !ScrollTrigger) return;
  gsap.registerPlugin(ScrollTrigger);
  document.documentElement.classList.add('cinema');

  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));
  const mm = gsap.matchMedia();
  const DESKTOP = '(min-width: 1100px)';

  /* ---------- Smooth scroll: desktop with a mouse only ---------- */
  if (window.Lenis && matchMedia('(hover: hover) and (pointer: fine) and (min-width: 1100px)').matches) {
    const offset = -(parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop) || 104);
    const lenis = new window.Lenis({ lerp: 0.11, wheelMultiplier: 0.9, anchors: { offset }, autoRaf: false });
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add((t) => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
    window.axLenis = lenis;
  }

  /* ---------- Home hero: the type lifts away and the field drifts slower behind it ---------- */
  const hero = $('.hx');
  if (hero) {
    const tl = gsap.timeline({ scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: true } });
    tl.to('.hx__t', { yPercent: -18, opacity: 0.3, ease: 'none' }, 0)
      .to('.hx__field', { yPercent: 14, ease: 'none' }, 0)
      .to('.hx__index', { yPercent: -10, opacity: 0.4, ease: 'none' }, 0);
  }

  /* ---------- Scroll progress: a hairline across the top ---------- */
  const bar = document.createElement('div');
  bar.className = 'scroll-progress';
  bar.setAttribute('aria-hidden', 'true');
  document.body.appendChild(bar);
  gsap.to(bar, { scaleX: 1, ease: 'none', scrollTrigger: { trigger: document.documentElement, start: 'top top', end: 'bottom bottom', scrub: 0.3 } });

  /* ---------- Project cards: the picture drifts inside its frame ---------- */
  $$('.work-card__media .case-visual').forEach((frame) => {
    const pic = frame.querySelector('img, span');
    if (!pic) return;
    gsap.fromTo(pic, { yPercent: -6, scale: 1.12 }, {
      yPercent: 6, scale: 1.12, ease: 'none',
      scrollTrigger: { trigger: frame, start: 'top bottom', end: 'bottom top', scrub: true },
    });
  });

  /* ---------- Approach photo: the picture inside pushes in while the frame pulls back ---------- */
  $$('.approach img').forEach((img) => {
    gsap.fromTo(img, { scale: 1.18 }, { scale: 1, ease: 'none',
      scrollTrigger: { trigger: img.parentElement, start: 'top bottom', end: 'bottom top', scrub: true } });
  });

  /* ---------- Interlude: the photograph opens out to the full screen, then the line arrives ---------- */
  $$('[data-interlude]').forEach((sec) => {
    const frame = $('.interlude__frame', sec);
    const pic = $('img', sec);
    const text = $('.interlude__text', sec);
    mm.add(DESKTOP, () => {
      const tl = gsap.timeline({ scrollTrigger: { trigger: sec, pin: true, start: 'top top', end: '+=110%', scrub: 0.8 } });
      tl.fromTo(frame, { clipPath: 'inset(16% 24% 16% 24% round 6px)' }, { clipPath: 'inset(0% 0% 0% 0% round 0px)', ease: 'power2.inOut', duration: 1 }, 0)
        .fromTo(pic, { scale: 1.35 }, { scale: 1, ease: 'power2.out', duration: 1.2 }, 0)
        .fromTo(text, { autoAlpha: 0, y: 60 }, { autoAlpha: 1, y: 0, ease: 'power3.out', duration: 0.5 }, 0.65);
    });
    mm.add('(max-width: 1099px)', () => {
      gsap.fromTo(pic, { scale: 1.25, yPercent: -6 }, { scale: 1.05, yPercent: 6, ease: 'none',
        scrollTrigger: { trigger: sec, start: 'top bottom', end: 'bottom top', scrub: true } });
    });
  });

  /* ---------- Case pages: the title plate drifts as you scroll ---------- */
  $$('.case-visual--wide > span').forEach((span) => {
    gsap.fromTo(span, { yPercent: -30 }, { yPercent: 30, ease: 'none',
      scrollTrigger: { trigger: span.parentElement, start: 'top bottom', end: 'bottom top', scrub: true } });
  });

  /* ---------- Section panels: paper panels rise and widen into place ---------- */
  $$('.home main > .section.panel').forEach((panel) => {
    gsap.fromTo(panel, { scale: 0.96, borderRadius: 18 }, { scale: 1, borderRadius: 4, ease: 'none', transformOrigin: '50% 0%',
      scrollTrigger: { trigger: panel, start: 'top bottom', end: 'top 35%', scrub: true } });
  });

  /* ---------- pull: the photo starts full width and settles into its frame ---------- */
  $$('[data-cine="pull"]').forEach((el) => {
    gsap.fromTo(el,
      { scale: () => Math.max(1, window.innerWidth / el.offsetWidth) },
      { scale: 1, ease: 'none', transformOrigin: '50% 50%',
        scrollTrigger: { trigger: el, start: 'top bottom', end: 'center 55%', scrub: true, invalidateOnRefresh: true } });
  });

  /* ---------- push: the photo drifts and settles inside its frame ---------- */
  $$('[data-cine="push"] img').forEach((img) => {
    gsap.fromTo(img,
      { scale: 1.14, yPercent: -5 },
      { scale: 1, yPercent: 5, ease: 'none',
        scrollTrigger: { trigger: img.parentElement, start: 'top bottom', end: 'bottom top', scrub: true } });
  });

  /* ---------- Home selected work: a pinned horizontal film strip (desktop) ---------- */
  const stack = $('.case-stack');
  if (stack) {
    mm.add(DESKTOP, () => {
      // the frame sits outside the padded container, so it spans the full width when pinned
      const home = stack.parentNode;
      const container = stack.closest('.container');
      const viewport = document.createElement('div');
      viewport.className = 'strip-viewport';
      container.after(viewport);
      viewport.appendChild(stack);
      stack.classList.add('is-strip');
      const distance = () => {
        const cs = getComputedStyle(viewport);
        const inner = viewport.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
        return Math.max(0, stack.scrollWidth - inner); // last card ends on the alignment line
      };

      const strip = gsap.to(stack, {
        x: () => -distance(),
        ease: 'none', // required: keeps scroll and horizontal position 1:1
        scrollTrigger: { trigger: viewport, pin: viewport, start: 'center center', end: () => '+=' + distance(), scrub: 0.6, invalidateOnRefresh: true },
      });

      // each mockup swings round to face the camera as its card enters the frame
      $$('.case', stack).forEach((card) => {
        const mock = $('.case-visual > div', card);
        if (!mock) return;
        gsap.fromTo(mock, { '--ry': '-28deg', '--rx': '4deg' }, {
          '--ry': '0deg', '--rx': '0deg', ease: 'none',
          scrollTrigger: { trigger: card, containerAnimation: strip, start: 'left right', end: 'center 60%', scrub: true },
        });
      });

      return () => {
        stack.classList.remove('is-strip');
        home.appendChild(stack);
        viewport.remove();
      };
    });
  }

  /* ---------- Services overview: the cards stack like a deck (desktop) ---------- */
  const deck = $$('.svc-cards > .svc-card');
  if (deck.length > 1) {
    mm.add(DESKTOP, () => {
      deck.slice(0, -1).forEach((card, i) => {
        const next = deck[i + 1];
        gsap.to(card, {
          scale: 0.93, transformOrigin: '50% 0%', ease: 'none',
          scrollTrigger: {
            trigger: next, start: 'top bottom', scrub: true, invalidateOnRefresh: true,
            end: () => 'top ' + (parseFloat(getComputedStyle(next).top) || 0) + 'px', // when the next card lands
          },
        });
      });
    });
  }

  /* ---------- Process: held on screen while a line draws across the steps (desktop) ---------- */
  $$('.steps--out').forEach((steps) => {
    mm.add(DESKTOP, () => {
      const items = $$(':scope > li', steps);
      const frame = steps.closest('.container');
      const bar = document.createElement('i');
      bar.className = 'steps__progress';
      bar.setAttribute('aria-hidden', 'true');
      steps.prepend(bar);
      steps.classList.add('is-scrubbed');

      const tl = gsap.timeline({
        scrollTrigger: { trigger: frame, pin: true, start: 'center center', end: '+=' + items.length * 240, scrub: 0.6 },
      });
      tl.fromTo(bar, { scaleX: 0 }, { scaleX: 1, ease: 'none', duration: items.length }, 0);
      // only the big number dims (to 50%, still 3:1+ as large text); headings and copy keep full contrast
      const num = (li) => li.querySelector('.step-no') || li;
      items.forEach((li, i) => {
        tl.fromTo(li, { y: 16 }, { y: 0, duration: 0.6, ease: 'power2.out' }, i + 0.05);
        tl.fromTo(num(li), { opacity: 0.5 }, { opacity: 1, duration: 0.6, ease: 'power2.out' }, i + 0.05);
      });

      return () => { bar.remove(); steps.classList.remove('is-scrubbed'); };
    });
  });

  /* ---------- Goal finder and service rows: a photo of the service follows the cursor (fine pointers) ---------- */
  const previewList = (list, offsetX) => {
    const links = $$('a[data-preview]', list);
    if (!links.length) return;
    const fig = document.createElement('figure');
    fig.className = 'goal-preview';
    fig.setAttribute('aria-hidden', 'true');
    const pic = new Image();
    pic.alt = ''; pic.decoding = 'async';
    fig.appendChild(pic);
    document.body.appendChild(fig);
    gsap.set(fig, { xPercent: -50, yPercent: -50, scale: 0.6, autoAlpha: 0 });
    const xTo = gsap.quickTo(fig, 'x', { duration: 0.55, ease: 'power3' });
    const yTo = gsap.quickTo(fig, 'y', { duration: 0.55, ease: 'power3' });
    let shown = false;
    const place = (e) => { const x = e.clientX + offsetX, y = e.clientY; if (!shown) gsap.set(fig, { x, y }); xTo(x); yTo(y); };
    list.addEventListener('pointermove', place);
    links.forEach((a) => a.addEventListener('pointerenter', (e) => {
      const src = (window.axBase || '') + a.dataset.preview;
      if (pic.getAttribute('src') !== src) pic.src = src;
      place(e); shown = true;
      gsap.to(fig, { autoAlpha: 1, scale: 1, rotation: gsap.utils.random(-4, 4), duration: 0.45, ease: 'power3.out', overwrite: 'auto' });
    }));
    list.addEventListener('pointerleave', () => {
      shown = false;
      gsap.to(fig, { autoAlpha: 0, scale: 0.6, duration: 0.3, ease: 'power2.in', overwrite: 'auto' });
    });
  };
  if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
    $$('.goal-list').forEach((l) => previewList(l, 240));
    $$('.svc-index').forEach((l) => previewList(l, 220));
  }

  /* ---------- About hero: the portrait pushes in as you scroll away ---------- */
  $$('.page-hero .band img').forEach((img) => {
    gsap.to(img, {
      scale: 1.12, yPercent: 5, ease: 'none',
      scrollTrigger: { trigger: img.closest('.page-hero'), start: 'top top', end: 'bottom top', scrub: true },
    });
  });

  /* ---------- About values: held while each point takes focus in turn (desktop) ---------- */
  $$('.steps--focus').forEach((steps) => {
    mm.add(DESKTOP, () => {
      const items = $$(':scope > li', steps);
      const frame = steps.closest('.container');
      const bar = document.createElement('i');
      bar.className = 'steps__progress';
      bar.setAttribute('aria-hidden', 'true');
      steps.prepend(bar);
      steps.classList.add('is-scrubbed');
      // only the big number dims (to 50%, still 3:1+ as large text); headings and copy keep full contrast
      const nums = items.map((li) => li.querySelector('.step-no') || li);
      gsap.set(nums, { opacity: 0.5 });

      const tl = gsap.timeline({
        scrollTrigger: { trigger: frame, pin: true, start: 'center center', end: '+=' + items.length * 260, scrub: 0.6 },
      });
      tl.fromTo(bar, { scaleX: 0 }, { scaleX: 1, ease: 'none', duration: items.length }, 0);
      items.forEach((li, i) => {
        tl.to(li, { y: -6, duration: 0.35, ease: 'power2.out' }, i);
        tl.to(nums[i], { opacity: 1, duration: 0.35, ease: 'power2.out' }, i);
        // each point steps back as the next takes focus; the last one stays lit
        if (i < items.length - 1) {
          tl.to(li, { y: 0, duration: 0.35, ease: 'power2.in' }, i + 0.8);
          tl.to(nums[i], { opacity: 0.5, duration: 0.35, ease: 'power2.in' }, i + 0.8);
        }
      });

      return () => { bar.remove(); steps.classList.remove('is-scrubbed'); };
    });
  });

  /* ---------- Work page: filtering animates cards to their new places (Flip) ---------- */
  const workGrid = $('[data-work-grid]');
  const filterBar = $('.filters');
  if (workGrid && filterBar) {
    const s = document.createElement('script');
    s.src = (window.axBase || '') + 'assets/js/vendor/Flip.min.js';
    s.onload = () => {
      const { Flip } = window;
      if (!Flip) return;
      gsap.registerPlugin(Flip);
      let state = null;
      // capture runs before main.js applies the filter: remember where every card was
      filterBar.addEventListener('click', (e) => {
        if (e.target.closest('[data-filter]')) state = Flip.getState($$('.work-card', workGrid));
      }, true);
      // bubbling runs after the filter: animate from the old layout to the new one
      filterBar.addEventListener('click', () => {
        if (!state) return;
        const from = state; state = null;
        workGrid.classList.add('is-flipping');
        Flip.from(from, {
          // cards stay in the layout (the grid takes its new height at once); only
          // leaving cards float, clipped to the grid while they fade
          duration: 0.75, ease: 'power3.inOut', absolute: false, absoluteOnLeave: true, nested: true, scale: true,
          onEnter: (els) => gsap.fromTo(els, { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.6, delay: 0.2, ease: 'power3.out' }),
          onLeave: (els) => gsap.to(els, { opacity: 0, scale: 0.9, duration: 0.4, ease: 'power2.in' }),
          // Flip clears its inline transforms just after this callback; re-enable the
          // cards' CSS transitions a moment later so they don't re-animate that reset
          onComplete: () => gsap.delayedCall(0.1, () => { workGrid.classList.remove('is-flipping'); ScrollTrigger.refresh(); }),
        });
      });
    };
    document.head.appendChild(s);
  }

  // layout settles once fonts are in; recalculate trigger positions then
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => ScrollTrigger.refresh());
})();
