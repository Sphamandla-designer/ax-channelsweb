# AX-Channels website

Static site. Upload the contents of this folder to the web root of axchannels.co.za
(the folder that serves https://axchannels.co.za/). No build step or server code needed.

## Pages
/  ·  /about/  ·  /services/  ·  /work/  ·  /pricing/  ·  /insights/
/services/website-design/  ·  /services/ui-ux-design/  ·  /services/saas-enterprise-design/
/services/mobile-app-design/  ·  /services/branding/

Links use clean root paths (/about/), so preview through a local server, not by
double-clicking a file:  `npx serve .`  or  `python3 -m http.server`  in this folder.

## Analytics (Google Analytics 4, behind cookie consent)
1. Create a GA4 property for axchannels.co.za and copy its measurement ID (G-…).
2. Replace `G-XXXXXXXXXX` in `assets/js/analytics.js`. Until then nothing loads or is sent.
3. GA4 only loads after a visitor presses "Accept analytics" in the cookie banner.
   "Cookie settings" in every footer reopens the choice.
4. Events sent (no names, numbers or messages): `page_view`, `service_page_view`,
   `case_study_view`, `whatsapp_click`, `phone_click`, `email_click`, `cta_click`,
   `form_start`, `form_validation_error` (field names only), `whatsapp_open`,
   `whatsapp_popup_blocked`, `generate_lead`. Mark `generate_lead` as a key event in GA4.
5. Set GA4 Admin > Data retention, then update the privacy policy if needed.

## After launch
- Submit https://axchannels.co.za/sitemap.xml in Google Search Console.
- Check the social preview with the Facebook Sharing Debugger or LinkedIn Post Inspector.
- Update <lastmod> in sitemap.xml when page content changes.
