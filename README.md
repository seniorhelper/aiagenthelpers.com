# aiagenthelpers.com

Static site on GitHub Pages. Edit `_build/content/*.html` (articles and service pages) or `_build/pages.py` (home, hubs, checkup, about, contact, legal), then run `python _build/build.py`. Run `node _build/lint.mjs` before publishing.

Forms post to the company lead server from `assets/js/site.js` (honeypot, 3-second guard, one retry). No outside form service. The analytics ID lives in `_build/ga4-id.txt`; the page security policy is generated from it.
