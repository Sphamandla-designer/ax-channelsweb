# AX-Channels website

Static site. Upload the contents of this folder to the web root of axchannels.co.za
(the folder that serves https://axchannels.co.za/). No build step or server code needed.

## Pages
/  ·  /about/  ·  /services/  ·  /work/  ·  /pricing/  ·  /insights/
/services/website-design/  ·  /services/ui-ux-design/  ·  /services/saas-enterprise-design/
/services/mobile-app-design/  ·  /services/branding/

Links use clean root paths (/about/), so preview through a local server, not by
double-clicking a file:  `npx serve .`  or  `python3 -m http.server`  in this folder.

## Analytics (Plausible)
1. Create a Plausible account and add the site `axchannels.co.za`.
2. Under Site settings > Goals, add three custom event goals with these exact names:
   `WhatsApp Click`, `Phone Click`, `Form Submit`.
3. Under Site settings > Custom properties, add `page`, `label` and `need`
   to see where clicks came from and which service a form asked for.
Nothing is tracked until the site is added in Plausible. No cookies are used.

## After launch
- Submit https://axchannels.co.za/sitemap.xml in Google Search Console.
- Check the social preview with the Facebook Sharing Debugger or LinkedIn Post Inspector.
- Update <lastmod> in sitemap.xml when page content changes.
