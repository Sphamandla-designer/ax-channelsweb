/* AX-Channels: cookie consent and Google Analytics 4.
   Google Analytics only loads after a visitor accepts analytics cookies.
   Replace GA_ID below with the real measurement ID (one place for the whole site). */
(function () {
  'use strict';
  var GA_ID = 'G-XXXXXXXXXX';
  var KEY = 'ax-consent-v1';
  var MAX_AGE = 365 * 24 * 60 * 60 * 1000; // ask again after 12 months
  var me = document.currentScript;
  var ROOT = me ? me.src.replace(/assets\/js\/analytics\.js.*$/, '') : '/';
  var granted = false, loaded = false;

  // ---------- consent storage ----------
  function read() {
    try {
      var v = JSON.parse(localStorage.getItem(KEY) || 'null');
      if (v && typeof v.analytics === 'boolean' && Date.now() - v.t < MAX_AGE) return v;
    } catch (e) {}
    return null;
  }
  function save(analytics) {
    try { localStorage.setItem(KEY, JSON.stringify({ analytics: !!analytics, t: Date.now() })); } catch (e) {}
  }

  // ---------- Google Analytics ----------
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  var placeholder = /X{6,}/.test(GA_ID);

  function pageType() {
    var p = location.pathname;
    if (/\/services\/[a-z-]+\/?$/.test(p)) return 'service';
    if (/\/work\/[a-z-]+\.html$/.test(p)) return 'case_study';
    return '';
  }
  function start() {
    granted = true;
    window['ga-disable-' + GA_ID] = false;
    if (loaded) return;
    loaded = true;
    if (placeholder) { if (window.console) console.info('AX-Channels analytics: add the GA4 measurement ID in assets/js/analytics.js'); return; }
    gtag('js', new Date());
    gtag('consent', 'default', { analytics_storage: 'granted', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' });
    gtag('config', GA_ID);
    var t = pageType();
    if (t === 'service') gtag('event', 'service_page_view', { page_path: location.pathname });
    if (t === 'case_study') gtag('event', 'case_study_view', { page_path: location.pathname });
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(GA_ID);
    document.head.appendChild(s);
  }
  function stop() {
    granted = false;
    window['ga-disable-' + GA_ID] = true;
    // remove Google Analytics cookies on this domain
    document.cookie.split(';').forEach(function (c) {
      var n = c.split('=')[0].trim();
      if (/^_ga/.test(n)) {
        var host = location.hostname, parts = host.split('.');
        for (var i = 0; i < parts.length - 1; i++) {
          var d = parts.slice(i).join('.');
          document.cookie = n + '=; Max-Age=0; path=/; domain=.' + d;
        }
        document.cookie = n + '=; Max-Age=0; path=/';
      }
    });
  }

  // Event helper used by the site scripts. Sends nothing without consent.
  // Never pass names, phone numbers, emails or free text to it.
  window.axEvent = function (name, params) {
    if (!granted || placeholder) return;
    try { gtag('event', name, params || {}); } catch (e) {}
  };

  // WhatsApp, phone, email and main call-to-action clicks
  document.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var href = a.getAttribute('href') || '';
    var text = (a.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 60);
    var p = { link_url: href.split('?')[0], link_text: text, page_path: location.pathname };
    if (/^https:\/\/(wa\.me|api\.whatsapp\.com)\//.test(href)) window.axEvent('whatsapp_click', p);
    else if (href.indexOf('tel:') === 0) window.axEvent('phone_click', p);
    else if (href.indexOf('mailto:') === 0) window.axEvent('email_click', p);
    if (/^(Book|Start|See our work|Message us|Get )/i.test(text)) window.axEvent('cta_click', p);
  }, true);

  // ---------- consent banner ----------
  var CSS = '.axc{box-sizing:border-box;position:fixed;left:16px;bottom:16px;z-index:9990;width:min(440px,calc(100vw - 32px));max-height:calc(100vh - 32px);overflow:auto;padding:22px;border-radius:20px;background:#141414;color:#F5F3EE;border:1px solid rgba(255,255,255,.18);box-shadow:0 20px 60px rgba(0,0,0,.5);font:14px/1.55 Inter,system-ui,sans-serif;text-align:left}' +
    '.axc[hidden]{display:none}.axc p{margin:0 0 14px;color:#C9C6BF}.axc .axc-h{margin:0 0 6px;font-size:16px;font-weight:500;color:#F5F3EE}' +
    '.axc a{color:#F5F3EE;text-decoration:underline;text-underline-offset:3px}' +
    '.axc-b{display:flex;flex-wrap:wrap;gap:8px;align-items:center}' +
    '.axc button{font:inherit;font-size:14px;cursor:pointer;min-height:44px;padding:0 18px;border-radius:999px}' +
    '.axc .axc-y{background:#F5F3EE;color:#0A0A0A;border:1px solid #F5F3EE;font-weight:500}' +
    '.axc .axc-n{background:transparent;color:#F5F3EE;border:1px solid rgba(255,255,255,.55);font-weight:500}' +
    '.axc .axc-l{background:none;border:0;color:#F5F3EE;text-decoration:underline;text-underline-offset:3px;padding:0 6px}' +
    '.axc button:focus-visible,.axc input:focus-visible,.axc a:focus-visible{outline:2px solid #FF6A5F;outline-offset:3px}' +
    '.axc-m{border-top:1px solid rgba(255,255,255,.14);margin:4px 0 14px;padding-top:14px;display:flex;flex-direction:column;gap:12px}.axc-m[hidden]{display:none}' +
    '.axc-o{display:flex;gap:12px;align-items:flex-start}.axc-o input{width:20px;height:20px;margin:2px 0 0;accent-color:#FF3B2F;flex:none}.axc-o span{display:block;color:#C9C6BF}.axc-o b{display:block;font-weight:500;color:#F5F3EE}';

  var box = null;
  function build() {
    if (box) return box;
    var st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
    box = document.createElement('div');
    box.className = 'axc';
    box.setAttribute('role', 'region');
    box.setAttribute('aria-label', 'Cookie preferences');
    box.hidden = true;
    box.innerHTML =
      '<p class="axc-h">Cookies on this site</p>' +
      '<p>We\'d like to use Google Analytics cookies to see which pages help people find us. They stay off unless you accept. Read our <a href="' + ROOT + 'privacy-policy/#cookies">privacy policy</a>.</p>' +
      '<div class="axc-m" id="axc-m" hidden>' +
        '<label class="axc-o"><input type="checkbox" checked disabled><span><b>Necessary</b>Remembers your cookie choice. Always on.</span></label>' +
        '<label class="axc-o"><input type="checkbox" id="axc-a"><span><b>Analytics</b>Google Analytics: pages visited and which buttons were used. No names, numbers or messages.</span></label>' +
      '</div>' +
      '<div class="axc-b">' +
        '<button type="button" class="axc-y" data-c="accept">Accept analytics</button>' +
        '<button type="button" class="axc-n" data-c="reject">Reject</button>' +
        '<button type="button" class="axc-l" data-c="manage" aria-expanded="false" aria-controls="axc-m">Manage preferences</button>' +
        '<button type="button" class="axc-y" data-c="save" hidden>Save preferences</button>' +
      '</div>';
    document.body.appendChild(box);
    box.addEventListener('click', function (e) {
      var b = e.target.closest('button[data-c]');
      if (!b) return;
      var c = b.getAttribute('data-c');
      if (c === 'accept') decide(true);
      else if (c === 'reject') decide(false);
      else if (c === 'save') decide(box.querySelector('#axc-a').checked);
      else if (c === 'manage') manage(true);
    });
    box.addEventListener('keydown', function (e) { if (e.key === 'Escape' && read()) close(); });
    return box;
  }
  var opener = null;
  function manage(on) {
    var m = box.querySelector('#axc-m'), btn = box.querySelector('[data-c="manage"]'), sv = box.querySelector('[data-c="save"]');
    m.hidden = !on; sv.hidden = !on; btn.hidden = on; btn.setAttribute('aria-expanded', on ? 'true' : 'false');
    box.querySelector('#axc-a').checked = granted;
    if (on) box.querySelector('#axc-a').focus();
  }
  function open(withPrefs) {
    build(); box.hidden = false; manage(!!withPrefs);
  }
  function close() {
    if (!box) return;
    box.hidden = true;
    if (opener) { try { opener.focus(); } catch (e) {} opener = null; }
  }
  function decide(analytics) {
    save(analytics);
    if (analytics) start(); else stop();
    close();
  }

  // "Cookie settings" links in the footer
  document.addEventListener('click', function (e) {
    var t = e.target.closest ? e.target.closest('[data-cookie-settings]') : null;
    if (!t) return;
    e.preventDefault();
    opener = t;
    open(true);
  });

  var choice = read();
  if (choice && choice.analytics) start();
  function init() { if (!read()) open(false); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
