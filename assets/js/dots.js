/* AX-Channels: the hero's dotted texture, redrawn on a canvas and animated (DESIGN.md §7, Home hero).
   The dots come from tools/build-dots.py (window.AX_DOTS), the same picture as contact-dots.webp,
   which stays in the page as the still fallback (no JS, reduced motion, until the first frame).
   A slow diagonal wave lets each dot swell and settle; on fine pointers the dots near the cursor grow.
   It never draws a dot larger than the original, pauses off screen and in hidden tabs, and caps DPR at 2. */
(function () {
  'use strict';
  var D = window.AX_DOTS;
  var host = document.querySelector('[data-dots]');
  if (!D || !host) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  var raw = atob(D.d), n = D.cols * D.rows, R = new Float32Array(n), G = new Uint8Array(n);
  for (var k = 0; k < n; k++) { R[k] = raw.charCodeAt(k * 2) / 255 * 1.2; G[k] = raw.charCodeAt(k * 2 + 1); }

  var cv = document.createElement('canvas');
  cv.setAttribute('aria-hidden', 'true');
  host.appendChild(cv);
  var ctx = cv.getContext('2d');
  var W = 0, H = 0, dpr = 1, px = 0, py = 0, half = 0;
  var hero = host.closest('.hx') || document.body;
  var mx = -1e4, my = -1e4, pull = 0, pullTo = 0;
  var fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
  var running = false, visible = true, raf = 0, t0 = performance.now(), drawn = false;

  function size() {
    var r = cv.getBoundingClientRect();
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = Math.max(1, Math.round(r.width * dpr)); H = Math.max(1, Math.round(r.height * dpr));
    cv.width = W; cv.height = H;
    px = D.sx * W; py = D.sy * H; half = (px + py) / 4;
  }

  function frame(now) {
    raf = 0;
    var t = (now - t0) / 1000;
    pull += (pullTo - pull) * 0.08;
    ctx.clearRect(0, 0, W, H);
    var sig = 2.4 * px, s2 = 2 * sig * sig;
    for (var j = 0, k = 0; j < D.rows; j++) {
      var y = (D.oy + j) * py;
      for (var i = 0; i < D.cols; i++, k++) {
        var r = R[k];
        if (!r) continue;
        var x = (D.ox + i) * px;
        // a wave travelling up and to the right; each dot breathes between 70% and 100% of its size
        var w = 0.5 + 0.5 * Math.sin(t * 0.9 - i * 0.34 + j * 0.22);
        var s = 0.7 + 0.3 * w, g = G[k] * (0.82 + 0.18 * w);
        if (pull > 0.01) {
          var dx = x - mx, dy = y - my, b = pull * Math.exp(-(dx * dx + dy * dy) / s2);
          s = Math.min(1, s + 0.45 * b); g = Math.min(255, g + 70 * b);
        }
        g = g | 0;
        ctx.fillStyle = 'rgb(' + g + ',' + g + ',' + g + ')';
        ctx.beginPath();
        ctx.arc(x, y, r * half * s, 0, 6.2832);
        ctx.fill();
      }
    }
    if (!drawn) { drawn = true; host.classList.add('is-live'); }
    if (running) raf = requestAnimationFrame(frame);
  }

  function play() { if (!running && visible && !document.hidden) { running = true; raf = raf || requestAnimationFrame(frame); } }
  function stop() { running = false; if (raf) { cancelAnimationFrame(raf); raf = 0; } }

  size();
  if ('ResizeObserver' in window) new ResizeObserver(function () { size(); if (!running) frame(performance.now()); }).observe(cv);
  else window.addEventListener('resize', size);
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (e) { visible = e[0].isIntersecting; if (visible) play(); else stop(); }).observe(host);
  }
  document.addEventListener('visibilitychange', function () { if (document.hidden) stop(); else play(); });
  if (fine) {
    hero.addEventListener('pointermove', function (e) {
      var r = cv.getBoundingClientRect();
      mx = (e.clientX - r.left) * dpr; my = (e.clientY - r.top) * dpr; pullTo = 1;
    });
    hero.addEventListener('pointerleave', function () { pullTo = 0; });
  }
  play();
})();
