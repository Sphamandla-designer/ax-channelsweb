/* Google Analytics 4 for axchannels.co.za. Replace the measurement ID below (one place for the whole site). */
(function () {
  'use strict';
  var GA_ID = 'G-XXXXXXXXXX';
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  window.gtag('js', new Date());
  window.gtag('config', GA_ID);
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(GA_ID);
  document.head.appendChild(s);

  window.axEvent = function (name, params) { try { window.gtag('event', name, params || {}); } catch (e) {} };

  // WhatsApp, phone and email link clicks
  document.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var href = a.getAttribute('href') || '';
    var p = { link_url: href.split('?')[0], link_text: (a.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 60), page_path: location.pathname };
    if (/^https:\/\/(wa\.me|api\.whatsapp\.com)\//.test(href)) window.axEvent('whatsapp_click', p);
    else if (href.indexOf('tel:') === 0) window.axEvent('phone_click', p);
    else if (href.indexOf('mailto:') === 0) window.axEvent('email_click', p);
  }, true);

  // Form submits on pages without their own handler (the home form reports form_submit itself after validation)
  document.addEventListener('submit', function (e) {
    var f = e.target;
    if (f && f.id !== 'ax-contact-form') window.axEvent('form_submit', { form_id: f.id || f.getAttribute('name') || 'form', page_path: location.pathname });
  }, true);
})();
