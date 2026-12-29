"""Shared plumbing: page shell, links, images, header behaviour, form and project table. No visual decisions here."""
from html import escape
from pathlib import Path
from PIL import Image
from . import content as C

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "sites" / "assets"
_size = {}


def size(name):
    if name not in _size:
        _size[name] = Image.open(ASSETS / f"{name}.webp").size
    return _size[name]


class Page:
    """Knows where a page sits, so every link and image path is relative (works from disk, a subfolder or a domain)."""

    def __init__(self, design, key, export=False):
        self.d, self.key, self.export = design, key, export
        self.up = "" if key == "home" else "../"
        self.assets = self.up + ("assets/" if export else "../assets/")

    def url(self, key, frag=""):
        folder = next(n[2] for n in C.NAV if n[0] == key)
        tail = "" if self.export else "index.html"
        path = self.up + (folder + "/" if folder else "") + tail
        return (path or "./") + frag

    def img(self, name, alt="", cls="", sizes="100vw", eager=False, style=""):
        w, h = size(name)
        small = ASSETS / f"{name}-900.webp"
        srcset = f' srcset="{self.assets}{name}-900.webp {size(name + "-900")[0]}w, {self.assets}{name}.webp {w}w" sizes="{sizes}"' if small.exists() else ""
        load = ' fetchpriority="high"' if eager else ' loading="lazy"'
        return (f'<img src="{self.assets}{name}.webp"{srcset} alt="{escape(alt)}" width="{w}" height="{h}"{load}'
                + (f' class="{cls}"' if cls else "") + (f' style="{style}"' if style else "") + ">")

    def logo(self, white=False):
        n = "logo-white" if white else f"logo-{self.d.LOGO}"
        w, h = size(n)
        return f'<a class="logo" href="{self.url("home")}" aria-label="{C.SITE} home"><img src="{self.assets}{n}.webp" alt="{C.SITE}" width="{w}" height="{h}"></a>'

    def nav(self):
        return "".join(f'<a href="{self.url(k)}"{" aria-current=page" if k == self.key else ""}>{l}</a>' for k, l, _ in C.NAV)

    def quote(self, cls="btn btn--main", label="Get a quote", icon="ph-arrow-right"):
        return f'<a class="{cls}" href="{self.url("contact")}">{label}' + (f' <i class="ph {icon}" aria-hidden="true"></i>' if icon else "") + "</a>"

    def call(self, cls="btn btn--ghost"):
        return f'<a class="{cls}" href="tel:{C.TEL}"><i class="ph ph-phone" aria-hidden="true"></i> Call {C.PHONE}</a>'


def header(p):
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="head"><div class="wrap">
  {p.logo()}
  <nav class="nav" aria-label="Main">{p.nav()}</nav>
  {p.quote("btn btn--sm head__cta", icon="")}
  <button class="menu" type="button" aria-label="Menu" aria-expanded="false" aria-controls="drawer"><i class="ph ph-list" aria-hidden="true"></i></button>
</div></header>
<div class="drawer" id="drawer" hidden>
  <nav aria-label="Mobile">{p.nav()}</nav>
  <div class="drawer__foot">{p.quote()}{p.call()}</div>
</div>
<main id="main">"""


def icon(name):
    return f'<i class="ph {name}" aria-hidden="true"></i>'


def faq(items=None, cls="faq"):
    rows = "".join(f'<details name="faq"{" open" if i == 0 else ""}><summary>{q}<i class="ph ph-plus" aria-hidden="true"></i></summary><p>{a}</p></details>'
                   for i, (q, a) in enumerate(items or C.FAQ))
    return f'<div class="{cls}">{rows}</div>'


def filters(cls="filters", deco=lambda g, n: ""):
    """Buttons that filter the project table. deco() lets a design add its own control inside the button."""
    out = [f'<button type="button" data-filter="all" aria-pressed="true" style="--n:{C.DONE}">{deco("All", C.DONE)}<span>All</span><b>{C.DONE}</b></button>']
    for g in C.GROUPS:
        n = sum(1 for x in C.PROJECTS if x[5] == g)
        out.append(f'<button type="button" data-filter="{g}" aria-pressed="false" style="--n:{n}">{deco(g, n)}<span>{g}</span><b>{n}</b></button>')
    return f'<div class="{cls}" role="group" aria-label="Filter projects by sector">{"".join(out)}</div>'


def _cell(label, v, tag="td"):
    return f'<{tag} data-l="{label}"{" scope=row" if tag == "th" else ""}{"" if v else " class=blank"}>{escape(v)}</{tag}>'


def table(cls="record", caption="Completed projects"):
    rows = "".join(f'<tr data-g="{g}">{_cell("Project", n, "th")}{_cell("Type", t)}{_cell("Work", w)}{_cell("Worked with", c)}{_cell("Location", l)}</tr>'
                   for n, t, w, c, l, g in C.PROJECTS)
    return f"""<table class="{cls}" id="record"><caption class="vh">{caption}</caption>
<thead><tr><th scope="col">Project</th><th scope="col">Type</th><th scope="col">Work</th><th scope="col">Worked with</th><th scope="col">Location</th></tr></thead>
<tbody>{rows}</tbody></table>
<p class="vh" role="status" data-filter-status></p>"""


def ongoing(cls="ongoing"):
    return f'<ul class="{cls}">' + "".join(f"<li><b>{n}</b><span>{t}, {w.lower()}</span><small>{l}, with {c}</small></li>" for n, t, w, c, l in C.ONGOING) + "</ul>"


def form(p):
    opts = "".join(f'<option value="{k}">{n}</option>' for k, n, *_ in C.SERVICES)
    return f"""<form class="form" data-enquiry novalidate>
  <h2>Request a call back</h2>
  <div class="field"><label for="f-name">Name</label><input id="f-name" name="Name" autocomplete="name" required aria-describedby="e-name"><small class="err" id="e-name">Enter your name so we know who to ask for.</small></div>
  <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="Phone" type="tel" autocomplete="tel" inputmode="tel" pattern="[0-9+ ()\\-]{{8,}}" required aria-describedby="e-phone"><small class="err" id="e-phone">Enter a phone number with at least 8 digits.</small></div>
  <div class="field"><label for="f-email">Email (optional)</label><input id="f-email" name="Email" type="email" autocomplete="email" aria-describedby="e-email"><small class="err" id="e-email">Check the email address, or leave it blank.</small></div>
  <div class="field"><label for="f-service">Service</label><select id="f-service" name="Service"><option value="">Not sure yet</option>{opts}<option value="design">Design and engineering</option><option value="several">Several services</option></select></div>
  <div class="field field--wide"><label for="f-msg">What do you need?</label><textarea id="f-msg" name="Message" rows="4" required aria-describedby="e-msg h-msg"></textarea><small id="h-msg">For example, rewiring a 3BHK flat or lighting a warehouse.</small><small class="err" id="e-msg">Add a line about the job.</small></div>
  <div class="field--wide form__end"><button class="btn btn--main" type="submit">Send request {icon("ph-arrow-right")}</button>
  <p class="form__done" role="status" hidden><b>Your email app should now be open.</b> Press send there and we will call you back. If nothing opened, call {C.PHONE}.</p></div>
</form>"""


def shell(p, body):
    d = p.d
    title, desc = C.META[p.key]
    full = f"{C.SITE} | {title}" if p.key == "home" else f"{title} | {C.SITE}"
    review = "" if p.export else f'<script src="{p.assets}review.js" data-design="{d.KEY}" data-page="{p.key}" defer></script>\n'
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta name="theme-color" content="{d.THEME}">
<link rel="icon" href="{p.assets}favicon-{d.LOGO}.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{d.FONTS}&display=swap">
<link rel="stylesheet" href="https://unpkg.com/@phosphor-icons/web@2.1.1/src/regular/style.css">
<link rel="stylesheet" href="{p.assets}base.css">
<link rel="stylesheet" href="{p.up}style.css">
</head>
<body class="p-{p.key}">
{header(p)}
{body}
</main>
{d.footer(p)}
<script src="{p.assets}base.js" defer></script>
{review}{getattr(d, "SCRIPT", lambda p: "")(p)}</body>
</html>
"""
    assert "\u2014" not in html and "\u2013" not in html, f"dash in {d.KEY}/{p.key}"
    return html
