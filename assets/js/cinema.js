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

  /* ---------- Home hero: the camera pulls away as you scroll ---------- */
  const hero = $('.hero');
  if (hero) {
    const tl = gsap.timeline({ scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: true } });
    tl.to('.hero__panel', { scale: 0.94, transformOrigin: '50% 0%', ease: 'none' }, 0)
      .to('.hero__photo img', { scale: 1.16, ease: 'none' }, 0)
      .to('.hero__text, .hero__side', { yPercent: -8, opacity: 0.35, ease: 'none' }, 0);
  }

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

  /* ---------- Service pages: the hero photo drifts as you scroll away ---------- */
  const svcHero = $('.svc-hero');
  if (svcHero) {
    gsap.to('.svc-hero__media img', {
      scale: 1.12, yPercent: 6, ease: 'none',
      scrollTrigger: { trigger: svcHero, start: 'top top', end: 'bottom top', scrub: true },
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
      items.forEach((li, i) => {
        tl.fromTo(li, { opacity: 0.25, y: 16 }, { opacity: 1, y: 0, duration: 0.6, ease: 'power2.out' }, i + 0.05);
      });

      return () => { bar.remove(); steps.classList.remove('is-scrubbed'); };
    });
  });

  /* ---------- Goal finder: a photo of the service follows the cursor (fine pointers) ---------- */
  const goals = $$('.goal-list a[data-preview]');
  const goalList = $('.goal-list');
  if (goals.length && goalList && matchMedia('(hover: hover) and (pointer: fine)').matches) {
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
    const place = (e) => { const x = e.clientX + 240, y = e.clientY; // beside the cursor, clear of the text if (!shown) gsap.set(fig, { x, y }); xTo(x); yTo(y); };
    goalList.addEventListener('pointermove', place);
    goals.forEach((a) => a.addEventListener('pointerenter', (e) => {
      if (pic.getAttribute('src') !== a.dataset.preview) pic.src = a.dataset.preview;
      place(e); shown = true;
      gsap.to(fig, { autoAlpha: 1, scale: 1, rotation: gsap.utils.random(-4, 4), duration: 0.45, ease: 'power3.out', overwrite: 'auto' });
    }));
    goalList.addEventListener('pointerleave', () => {
      shown = false;
      gsap.to(fig, { autoAlpha: 0, scale: 0.6, duration: 0.3, ease: 'power2.in', overwrite: 'auto' });
    });
  }

  // layout settles once fonts are in; recalculate trigger positions then
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => ScrollTrigger.refresh());
})();
