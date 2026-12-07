/* AX-Channels: cookie consent and Google Analytics 4 (DESIGN.md §7, Cookie banner).
   Loaded only when tools/build-pages.py has a GA4_ID. Nothing is loaded and no cookie
   is set until the visitor accepts. Google Consent Mode v2 defaults are all "denied".
   The choice is kept for 12 months in localStorage ("ax-consent"); "Cookie settings"
   in the footer reopens the banner. Declining after accepting removes the _ga cookies. */
(function () {
  'use strict';
  var ID = window.AX_GA4;
  if (!ID) return;
  var KEY = 'ax-consent', YEAR = 365 * 864e5, loaded = false, banner = null;

  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = gtag;
  gtag('consent', 'default', {
    analytics_storage: 'denied', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied',
  });

  function read() {
    try {
      var v = JSON.parse(localStorage.getItem(KEY));
      if (v && (v.v === 'granted' || v.v === 'denied') && Date.now() - v.t < YEAR) return v.v;
    } catch (e) { /* storage blocked: ask again */ }
    return null;
  }
  function save(v) { try { localStorage.setItem(KEY, JSON.stringify({ v: v, t: Date.now() })); } catch (e) { /* ignore */ } }

  function load() {
    if (loaded) return;
    loaded = true;
    gtag('consent', 'update', { analytics_storage: 'granted' });
    gtag('js', new Date());
    gtag('config', ID);
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(ID);
    document.head.appendChild(s);
  }

  function clearCookies() {
    var host = location.hostname, domains = ['', host, '.' + host, '.' + host.replace(/^www\./, '')];
    document.cookie.split(';').forEach(function (c) {
      var name = c.split('=')[0].trim();
      if (!/^_ga/.test(name)) return;
      domains.forEach(function (d) {
        document.cookie = name + '=; Max-Age=0; path=/' + (d ? '; domain=' + d : '');
      });
    });
  }

  function choose(v) {
    var was = loaded;
    save(v);
    close();
    if (v === 'granted') { load(); return; }
    gtag('consent', 'update', { analytics_storage: 'denied' });
    clearCookies();
    if (was) location.reload(); // stop the tag that is already running
  }

  function privacyHref() {
    var s = document.querySelector('script[src*="assets/js/consent.js"]');
    return (s ? s.getAttribute('src').split('assets/js/')[0] : '') + 'privacy.html#cookies';
  }

  function open(fromSettings) {
    if (banner) { banner.querySelector('button').focus(); return; }
    banner = document.createElement('section');
    banner.className = 'consent';
    banner.setAttribute('aria-labelledby', 'consent-title');
    banner.innerHTML =
      '<h2 class="consent__t" id="consent-title">Cookies on this site</h2>' +
      '<p class="consent__p">With your permission we use Google Analytics cookies to see how people find and use the site, ' +
      'so we can improve it. No advertising cookies. <a href="' + privacyHref() + '">How we use them</a></p>' +
      '<div class="consent__act">' +
      '<button class="btn" type="button" data-consent="granted">Accept analytics</button>' +
      '<button class="btn btn--line" type="button" data-consent="denied">Decline</button>' +
      '</div>';
    banner.addEventListener('click', function (e) {
      var b = e.target.closest('[data-consent]');
      if (b) choose(b.getAttribute('data-consent'));
    });
    banner.addEventListener('keydown', function (e) { if (e.key === 'Escape' && read()) close(); });
    document.body.appendChild(banner);
    document.documentElement.classList.add('has-consent');
    requestAnimationFrame(function () { banner.classList.add('is-open'); });
    if (fromSettings) banner.querySelector('button').focus();
  }

  function close() {
    if (!banner) return;
    var b = banner;
    banner = null;
    document.documentElement.classList.remove('has-consent');
    b.classList.remove('is-open');
    setTimeout(function () { b.remove(); }, 300);
  }

  // Leads: WhatsApp, email and phone clicks (only once analytics is running)
  document.addEventListener('click', function (e) {
    if (!loaded) return;
    var a = e.target.closest('a[href]');
    if (!a) return;
    var h = a.getAttribute('href'), method = null;
    if (/wa\.me/.test(h)) method = 'whatsapp';
    else if (/^mailto:/.test(h)) method = 'email';
    else if (/^tel:/.test(h)) method = 'phone';
    if (method) gtag('event', 'generate_lead', { method: method, link_url: h.split('?')[0] });
  }, true);
  // the enquiry form, once it passes validation (main.js)
  document.addEventListener('ax:lead', function (e) {
    if (loaded) gtag('event', 'generate_lead', { method: 'enquiry_form', service: (e.detail && e.detail.service) || '' });
  });

  document.addEventListener('click', function (e) {
    if (e.target.closest('[data-consent-open]')) { e.preventDefault(); open(true); }
  });

  function start() {
    var v = read();
    if (v === 'granted') load();
    else if (!v) open(false);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
