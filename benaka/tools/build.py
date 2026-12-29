"""Build the static site: wraps each page body in src/pages/ with the shared head, header and footer.

Each page file starts with a meta block:
<!--
title: About Us
description: ...
out: about-us/index.html
nav: about
-->
Output keeps the old WordPress URLs (/about-us/, /our-service/, ...) so links and search rankings carry over.
Run: python tools/build.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "Sri Benaka Electricals"
PHONE_DISPLAY = "(+91) 99450 09694"
PHONE_TEL = "+919945009694"
EMAIL = "ganesh@benakaelectricals.com"

NAV = [
    ("home", "Home", "/"),
    ("about", "About Us", "/about-us/"),
    ("service", "Our Service", "/our-service/"),
    ("work", "Our Work", "/our-work/"),
    ("clients", "Clientele", "/clientele/"),
    ("contact", "Contact Us", "/contact-us/"),
]


def head(title, description):
    full = SITE if title == "Home" else f"{title} | {SITE}"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="#0d0e0c">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="/assets/img/hero-panel.webp">
<link rel="icon" href="/assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=JetBrains+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="https://unpkg.com/@phosphor-icons/web@2.1.1/src/regular/style.css">
<link rel="stylesheet" href="https://unpkg.com/@phosphor-icons/web@2.1.1/src/bold/style.css">
<link rel="stylesheet" href="/css/site.css">
<script>document.documentElement.classList.add("js")</script>
</head>
<body>
<div data-top-sentinel style="position:absolute;top:0;height:8px;width:1px"></div>"""


def header(active):
    links = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if key == active else ""}>{label}</a>' for key, label, href in NAV
    )
    mlinks = "".join(
        f'<a class="m-link" href="{href}"{" aria-current=\"page\"" if key == active else ""}>{label}<i class="ph ph-arrow-up-right"></i></a>'
        for key, label, href in NAV
    )
    return f"""
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="/" aria-label="{SITE} home">
      <span class="brand__mark" aria-hidden="true"></span>
      <span class="brand__name">Sri Benaka<span>Electricals</span></span>
    </a>
    <nav class="nav" aria-label="Main">{links}</nav>
    <a class="btn btn--sm head-cta" href="/contact-us/">Get a quote</a>
    <button class="menu-btn" aria-label="Menu" aria-expanded="false" aria-controls="mobile-menu"><span></span><span></span></button>
  </div>
</header>
<div class="mobile-menu" id="mobile-menu">
  {mlinks}
  <div class="m-foot">
    <a class="btn" href="/contact-us/">Get a quote <i class="ph-bold ph-arrow-right"></i></a>
    <a class="btn btn--ghost" href="tel:{PHONE_TEL}"><i class="ph ph-phone"></i> Call {PHONE_DISPLAY}</a>
  </div>
</div>
<main>"""


def footer():
    nav = "".join(f'<li><a href="{href}">{label}</a></li>' for _, label, href in NAV)
    return f"""
</main>
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="/"><span class="brand__mark" aria-hidden="true"></span><span class="brand__name">Sri Benaka<span>Electricals</span></span></a>
        <p class="muted" style="margin-top:18px;max-width:34ch">The one stop solution for all your electrical needs. Serving homes and businesses across Bengaluru since 2004.</p>
      </div>
      <div>
        <h4>Pages</h4>
        <ul>{nav}</ul>
      </div>
      <div>
        <h4>Visit</h4>
        <ul>
          <li class="muted">No. 285, 1st Cross, BHCS Layout,<br>Chikkalasandra, Uttarahalli,<br>Bengaluru 560 061</li>
          <li class="muted">Mon to Sat, 9:30 AM to 6:00 PM</li>
        </ul>
      </div>
      <div>
        <h4>Talk to us</h4>
        <ul>
          <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="https://wa.me/{PHONE_TEL[1:]}" target="_blank" rel="noopener">WhatsApp</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-word" aria-hidden="true">BENAKA</div>
    <div class="foot-base">
      <span>&copy; <span data-year>2026</span> {SITE}</span>
      <span>Licensed electrical contractor, Bengaluru</span>
    </div>
  </div>
</footer>
<script src="/js/site.js" defer></script>
</body>
</html>
"""


def closer(title="Want to know where to start?"):
    return f"""
<section class="closer">
  <span class="closer__bolt" aria-hidden="true"></span>
  <div class="wrap">
    <h2 data-reveal>{title}</h2>
    <div class="closer__row" data-reveal style="--d:1">
      <a class="btn" href="/contact-us/">Get a quote <i class="ph-bold ph-arrow-right"></i></a>
      <a class="btn btn--ghost" href="tel:{PHONE_TEL}"><i class="ph ph-phone"></i> Call {PHONE_DISPLAY}</a>
    </div>
  </div>
</section>"""


def build():
    for src in sorted((ROOT / "src" / "pages").glob("*.html")):
        text = src.read_text(encoding="utf-8")
        meta_m = re.match(r"<!--(.*?)-->", text, re.S)
        meta = dict(line.split(":", 1) for line in meta_m.group(1).strip().splitlines())
        meta = {k.strip(): v.strip() for k, v in meta.items()}
        body = text[meta_m.end():]
        body = body.replace("{{closer}}", closer()).replace("{{PHONE_DISPLAY}}", PHONE_DISPLAY).replace(
            "{{PHONE_TEL}}", PHONE_TEL).replace("{{EMAIL}}", EMAIL)
        body = re.sub(r"\{\{closer:(.*?)\}\}", lambda m: closer(m.group(1)), body)
        html = head(meta["title"], meta["description"]) + header(meta["nav"]) + body + footer()
        assert "—" not in html and "–" not in html, f"dash found in {src.name}"
        out = ROOT / meta["out"]
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
        print("built", out.relative_to(ROOT))


if __name__ == "__main__":
    build()
