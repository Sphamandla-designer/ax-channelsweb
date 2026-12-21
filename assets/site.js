/* AX-Channels site script: analytics events, home page stepper, review rows, contact form. */
(function () {
  'use strict';

  // ---- Analytics (Plausible custom events) ----
  function track(name, props) {
    try { if (typeof window.plausible === 'function') window.plausible(name, { props: props || {} }); } catch (e) {}
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var href = a.getAttribute('href') || '';
    var where = { page: location.pathname, label: (a.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 60) };
    if (href.indexOf('https://wa.me/') === 0) track('WhatsApp Click', where);
    else if (href.indexOf('tel:') === 0) track('Phone Click', where);
  }, true);

  // ---- Home: process stepper ----
  var tabs = document.querySelector('[data-b="steps"]');
  if (tabs) {
    var DATA = [
      ['Discover', 'A call or a Website & UX Review: your goals, your customers and what is not working.', ['Discovery call', 'Website & UX Review', 'What to fix first'], 'Starts with a conversation, not a quote.'],
      ['Scope and quote', 'A fixed scope, timeline and price. Work starts once the 50% deposit is paid.', ['Fixed scope', 'Timeline', 'Fixed price'], 'No surprise invoices.'],
      ['Research and structure', 'How your customers and team work, turned into user flows, a sitemap and wireframes.', ['User flows', 'Sitemap', 'Wireframes'], 'We design for how people actually work.'],
      ['Design and prototype', 'Visual design and a clickable prototype, refined over agreed review rounds.', ['Visual design', 'Clickable prototype', 'Review rounds'], 'You see it working before it is built.'],
      ['Launch and handover', 'Your site goes live or files go to your developers. You own every file and all source code.', ['Live launch', 'Developer handoff', 'All files & source code'], 'Yours to keep. No lock-in.']
    ];
    var ROW = 'display: flex; justify-content: space-between; align-items: center; gap: 16px; width: 100%; min-height: 76px; padding: 0 22px; border-radius: 16px; cursor: pointer; text-align: left; font: inherit; transition: background .25s, color .25s; ';
    var buttons = Array.prototype.slice.call(tabs.querySelectorAll('[data-step]'));
    var chip = document.querySelector('[data-b="outs"] span');
    var chipStyle = chip ? chip.getAttribute('style') : '';
    var step = 0;
    var put = function (k, v) { var el = document.querySelector('[data-b="' + k + '"]'); if (el) el.textContent = v; };
    var set = function (i) {
      step = (i + 5) % 5;
      buttons.forEach(function (b, j) {
        var on = j === step;
        b.setAttribute('aria-selected', on ? 'true' : 'false');
        b.setAttribute('style', ROW + (on ? 'background: #F5F3EE; color: #0A0A0A; border: 1px solid #F5F3EE' : 'background: rgba(255,255,255,.04); color: #F5F3EE; border: 1px solid rgba(255,255,255,.12)'));
        var dot = b.lastElementChild;
        if (dot) dot.setAttribute('style', 'width: 10px; height: 10px; border-radius: 50%; ' + (on ? 'background: #DE1F15' : (j < step ? 'background: #F5F3EE' : 'border: 1px solid rgba(255,255,255,.4)')));
      });
      var d = DATA[step];
      put('n', step + 1); put('num', '0' + (step + 1)); put('title', d[0]); put('text', d[1]); put('foot', d[3]);
      var outs = document.querySelector('[data-b="outs"]');
      if (outs) {
        outs.innerHTML = '';
        d[2].forEach(function (o) { var s = document.createElement('span'); s.setAttribute('style', chipStyle); s.textContent = o; outs.appendChild(s); });
      }
      Array.prototype.forEach.call(document.querySelectorAll('[data-b="segs"] span'), function (s, j) {
        s.style.background = j <= step ? '#FF3B2F' : 'rgba(255,255,255,.18)';
      });
    };
    buttons.forEach(function (b) { b.addEventListener('click', function () { set(+b.getAttribute('data-step')); }); });
    tabs.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown' || e.key === 'ArrowRight') { e.preventDefault(); set(step + 1); buttons[step].focus(); }
      if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') { e.preventDefault(); set(step - 1); buttons[step].focus(); }
    });
    var prev = document.querySelector('[data-act="prev"]');
    var next = document.querySelector('[data-act="next"]');
    if (prev) prev.addEventListener('click', function () { set(step - 1); });
    if (next) next.addEventListener('click', function () { set(step + 1); });
  }

  // ---- Home: pause the review rows while off screen ----
  var reviews = document.getElementById('reviews');
  if (reviews && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (es) {
      var state = es[0].isIntersecting ? 'running' : 'paused';
      Array.prototype.forEach.call(reviews.querySelectorAll('.rvm-track'), function (t) { t.style.animationPlayState = state; });
    }).observe(reviews);
  }

  // ---- Home: contact form -> WhatsApp ----
  var form = document.getElementById('ax-contact-form');
  if (form) {
    var phone = form.elements.phone;
    var SA = /^(?:\+?27|0)[1-9]\d{8}$/;
    var clean = function (v) { return v.replace(/[\s\-().]/g, ''); };
    var checkPhone = function () {
      var v = clean(phone.value);
      phone.setCustomValidity(v === '' || SA.test(v) ? '' : 'Enter a South African number, for example 060 123 4567 or +27 60 123 4567.');
    };
    phone.addEventListener('input', checkPhone);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      checkPhone();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var f = form.elements;
      var msg = "Hi AX-Channels, I'm " + f.name.value.trim() + ' from ' + f.business.value.trim() + ". I'd like: " + f.need.value + '. My WhatsApp: ' + phone.value.trim() + '.';
      var url = 'https://wa.me/27601020774?text=' + encodeURIComponent(msg);
      track('Form Submit', { page: location.pathname, need: f.need.value });
      var w = window.open(url, '_blank');
      if (w) { try { w.opener = null; } catch (err) {} } else { window.location.href = url; }
      var sent = document.getElementById('ax-sent');
      form.hidden = true;
      if (sent) { sent.hidden = false; sent.setAttribute('tabindex', '-1'); sent.focus(); }
    });
  }
})();
