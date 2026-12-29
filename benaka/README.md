# Sri Benaka Electricals: site redesign

A static site with no framework. It is plain HTML, CSS and JS, so it can be hosted anywhere (Vercel, Netlify, cPanel).

## Pages (the old WordPress URLs are kept, so existing links and Google rankings carry over)

| URL | Source |
| --- | --- |
| `/` | `src/pages/home.html` |
| `/about-us/` | `src/pages/about.html` |
| `/our-service/` | `src/pages/services.html` |
| `/our-work/` | `src/pages/work.html` |
| `/clientele/` | `src/pages/clients.html` |
| `/contact-us/` | `src/pages/contact.html` |

The header, footer and closing call-to-action are shared. They live in `tools/build.py`, along with the phone number and email.

## Editing

1. Edit a file in `src/pages/` (or the header/footer in `tools/build.py`).
2. Run `python tools/build.py`. This regenerates every `index.html`.
3. To preview, run `python -m http.server 5181` in this folder and open http://localhost:5181

Styles are in `css/site.css` and behaviour is in `js/site.js`. The theme follows the visitor's system setting, dark or light.

## Before going live

- **Contact form:** right now it checks the fields, then opens the visitor's email app with the request already written to ganesh@benakaelectricals.com. To have it send directly, connect a form service such as Formspree or Web3Forms (a free tier is enough) and change the submit handler in `js/site.js`.
- **Client logos:** the Clientele page and the home strip use typeset names. Swap in SVG logos if the client approves using them.
- **Images:** `hero-panel`, `switchgear`, `network-rack` and `drawings` are AI-generated stand-ins. The other photos come from the current site. Replace any of them with real project photos as they become available (keep the same file names in `assets/img/`).
- Fonts (Archivo, JetBrains Mono) and icons (Phosphor) load from Google Fonts and unpkg.

## The five new designs (`sites/`)

Open `sites/index.html` to compare them. Each one is a complete six-page site: Arc, Orbit, Current, Panel and Volt.

- **Shared text and the project list** are in `tools/sites/content.py`: services, FAQ, quotes, the 44 completed projects and the 3 on site now. Change something once and it updates in all five.
- **Each design** is one pair of files, for example `tools/sites/arc.py` (pages) and `tools/sites/arc.css` (style).
- **Rebuild:** `python tools/build_sites.py`
- **Export the chosen one:** `python tools/build_sites.py --export arc` writes a clean copy to `dist/`, without the comparison bar, ready to upload.
- **Contact form:** it opens the visitor's email app with the request written out. To send directly, connect a form service in `tools/sites/base.js`.
