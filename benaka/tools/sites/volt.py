"""Volt: type first, sharp corners, one lightning cut. The same jagged edge joins photo to page and blue to white."""
from html import escape

from . import content as C
from .base import faq, form, icon

KEY, LOGO, THEME = "volt", "bolt", "#f6f7f9"
FONTS = "family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500"


def tlink(p, key, label):
    return f'<a class="tlink" href="{p.url(key)}">{label} {icon("ph-arrow-right")}</a>'


def field(p, photo, alt):
    return f'<div class="shard"><div class="duo">{p.img(photo, alt, sizes="(max-width:900px) 100vw, 50vw", eager=True)}</div><span class="spark" aria-hidden="true"></span></div>'


def head(p, title, lead, photo, alt, extra=""):
    return f'<section class="hero hero--in"><div class="wrap"><h1>{title}</h1><p class="lead">{lead}</p>{extra}</div>{field(p, photo, alt)}</section>'


def closer(p, title="Call us about your project."):
    return f"""<section class="closer"><div class="wrap"><h2>{title}</h2><a class="mega" href="tel:{C.TEL}">{C.PHONE}</a><div class="closer__b"><p>Or send the details and get a free, itemised quote in under 24&nbsp;hours.</p>{p.quote("btn btn--white")}</div></div></section>"""


def quote(i, cls="quote"):
    q, who, role = C.QUOTES[i]
    return f'<figure class="{cls}"><blockquote>{q}</blockquote><figcaption>{who}, {role}</figcaption></figure>'


def shots(p, items):
    return '<div class="shots">' + "".join(f'<figure><div>{p.img(ph, alt, sizes="(max-width:900px) 100vw, 60vw")}</div><figcaption>{cap}</figcaption></figure>' for ph, alt, cap, _ in items) + "</div>"


def index(p):
    return "".join(f'<a href="{p.url("service", "#" + k)}">{n}<span class="cut" aria-hidden="true">{p.img(ph, "", sizes="300px")}</span></a> ' for k, n, _, _, ph, *_r in C.SERVICES)


def home(p):
    steps = "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d, _ in C.PROCESS)
    names = "".join(f"<li>{c}</li>" for c in C.CLIENTS)
    band = [("service", "Our services", "Six sectors"), ("work", "Our work", "Interiors to panel rooms"), ("clients", "Clientele", f"{C.DONE} completed projects"), ("contact", "Free quote", "In under 24 hours")]
    return f"""
<section class="hero"><div class="wrap">
  <p class="kicker">Electrical and IT contractors, Bengaluru</p>
  <h1><span class="l"><span>Power, placed</span></span><span class="l"><span>with precision<i>.</i></span></span></h1>
  <p class="lead">Electrical, IT and infrastructure work for homes, offices, hotels and factories. Designed, installed and maintained by one team.</p>
  <div class="row">{p.quote()}{tlink(p, "service", "View services")}</div></div>
  {field(p, "switchgear", "Switchgear in an LT panel room")}</section>
<nav class="strip" aria-label="Quick links"><div class="wrap">{"".join(f'<a href="{p.url(k)}"><span><strong>{a}</strong><small>{b}</small></span>{icon("ph-arrow-up-right")}</a>' for k, a, b in band)}</div></nav>

<section class="sec"><div class="wrap"><h2 class="vh">Services</h2><p class="index">{index(p)}</p></div></section>

<section class="bolt"><div class="wrap bolt__in"><h2>One contractor, from the substation to the last socket.</h2>
  <dl><div><dt>Projects completed</dt><dd>{C.DONE}</dd></div><div><dt>Years of experience</dt><dd>20+</dd></div><div><dt>Support after handover</dt><dd>24/7</dd></div></dl></div></section>

<section class="sec"><div class="wrap">{shots(p, C.WORK[:4])}<div class="after">{tlink(p, "work", "See our work")}</div></div></section>

<section class="sec sec--line"><div class="wrap how"><h2 class="big">How we run a job</h2><ol>{steps}</ol></div></section>

<section class="sec sec--tight"><div class="wrap">{quote(0, "quote quote--big")}</div></section>

<section class="sec sec--line"><div class="wrap"><ul class="names">{names}</ul><div class="after">{tlink(p, "clients", "See all projects")}</div></div></section>

<section class="sec sec--tight"><div class="wrap ask"><h2 class="big">Questions, answered</h2>{faq(C.FAQ[:4])}</div></section>
{closer(p)}"""


def about(p):
    life = "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in C.LIFECYCLE)
    prom = "".join(f"<div><dt>{t}</dt><dd>{d}</dd></div>" for t, d, _ in C.PROMISES)
    return f"""{head(p, "Engineers and contractors.", "An engineering, procurement and contracting company for public and private limited companies.", "drawings", "Single-line diagrams and a multimeter")}
<section class="sec"><div class="wrap essay"><p class="essay__a">Benaka is a solutions-based company with a young, energetic team and the technical strength to take on demanding assignments.</p><div class="essay__b"><p>We are known for finishing on time and within budget, with an outstanding safety record.</p><p>Our electrical design targets efficient use of power and leaves room for future growth. We draft for general contractors, builders, architects, engineering firms, project management consultants and interior designers.</p></div></div></section>
<section class="sec sec--line"><div class="wrap how"><h2 class="big">The full project life cycle</h2><ol>{life}</ol></div></section>
<section class="bolt"><div class="wrap"><h2 class="bolt__s">Our mission</h2><p class="bolt__m">{C.MISSION}</p></div></section>
<section class="sec"><div class="wrap"><dl class="prom">{prom}</dl></div></section>
{closer(p, "Bring us your next project.")}"""


def service(p):
    arts = "".join(f'<article id="{k}"><h2>{n}</h2><div class="arts__p">{p.img(ph, alt, sizes="(max-width:900px) 100vw, 45vw")}</div><div class="arts__t"><p>{t}</p><ul>{"".join(f"<li>{x}</li>" for x in inc)}</ul></div></article>' for k, n, _, t, ph, alt, inc, _ in C.SERVICES)
    caps = "".join(f"<li>{t}</li>" for t, _ in C.CAPS)
    return f"""{head(p, "Six sectors. One standard.", "Every installation is planned, installed and tested by the same team.", "hero-panel", "Electrician wiring a distribution panel", f'<div class="row">{p.quote()}</div>')}
<section class="sec"><div class="wrap arts">{arts}</div></section>
<section class="bolt"><div class="wrap bolt__in"><h2>Design and engineering, drawn before anything is wired.</h2><ul class="caps">{caps}</ul></div></section>
<section class="sec sec--tight"><div class="wrap">{quote(1, "quote quote--big")}</div></section>
{closer(p, "Not sure what you need? Call.")}"""


def work(p):
    return f"""{head(p, "Built, wired, handed over.", "Interiors, warehouses and panel rooms.", "warehouse-lighting", "Warehouse with high-bay lighting", tlink(p, "clients", f"See all {C.DONE} projects"))}
<section class="sec"><div class="wrap">{shots(p, C.WORK)}</div></section>
{closer(p, "Tell us about your space.")}"""


def record():
    """The project list, grouped by sector with the sector name set large beside its rows."""
    def td(l, v):
        return f'<td data-l="{l}"{"" if v else " class=blank"}>{escape(v)}</td>'
    out = ""
    for g in C.GROUPS:
        rows = [x for x in C.PROJECTS if x[5] == g]
        out += f'<tbody data-sector><tr data-g="{g}" data-head><th colspan="5" scope="rowgroup">{g} <sup>{len(rows)}</sup></th></tr>'
        out += "".join(f'<tr data-g="{g}"><th scope="row" data-l="Project">{escape(n)}</th>{td("Type", t)}{td("Work", w)}{td("Worked with", c)}{td("Location", l)}</tr>' for n, t, w, c, l, _ in rows) + "</tbody>"
    btn = "".join(f'<button type="button" data-filter="{v}" aria-pressed="{"true" if v == "all" else "false"}">{n}</button>' for v, n in [("all", "All sectors")] + [(g, g) for g in C.GROUPS])
    return f'<div class="filters" role="group" aria-label="Filter projects by sector">{btn}</div><table class="record"><caption class="vh">Completed projects by sector</caption><thead><tr><th scope="col">Project</th><th scope="col">Type</th><th scope="col">Work</th><th scope="col">Worked with</th><th scope="col">Location</th></tr></thead>{out}</table><p class="vh" role="status" data-filter-status></p>'


def clients(p):
    live = "".join(f"<li><b>{n}</b><span>{t}, {w.lower()}<br>{l}, with {c}</span></li>" for n, t, w, c, l in C.ONGOING)
    return f"""{head(p, f"{C.DONE} projects on record.", "Completed for offices, labs, hotels, hospitals, showrooms and factories.", "work-floor", "Open office floor with accent lighting")}
<section class="sec"><div class="wrap">{record()}</div></section>
<section class="bolt"><div class="wrap bolt__in"><h2>On site now</h2><ul class="live">{live}</ul></div></section>
<section class="sec"><div class="wrap duo2">{quote(0)}{quote(1)}</div></section>
{closer(p, "Add your project to the record.")}"""


def contact(p):
    return f"""<section class="chead"><div class="wrap"><h1>Start with a call.</h1><a class="mega" href="tel:{C.TEL}">{C.PHONE}</a></div></section>
<section class="sec cform"><div class="wrap contact"><dl><div><dt>Email</dt><dd><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></dd></div><div><dt>WhatsApp</dt><dd><a href="{C.WA}" target="_blank" rel="noopener">Message us</a></dd></div><div><dt>Open</dt><dd>{C.HOURS}</dd></div><div><dt>Office</dt><dd>{"<br>".join(C.ADDRESS)}<br><a href="{C.MAP}" target="_blank" rel="noopener">Open in Maps</a></dd></div></dl>{form(p)}</div></section>"""


def footer(p):
    return f"""<footer class="foot"><div class="wrap foot__in"><div>{p.logo(True)}<p>Electrical, IT and infrastructure contracting since 2004.</p></div><nav aria-label="Footer">{p.nav()}</nav><address>{"<br>".join(C.ADDRESS)}<br>{C.HOURS}</address><div><a href="tel:{C.TEL}">{C.PHONE}</a><br><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></div></div><div class="wrap foot__c">&copy; 2026 {C.SITE}</div></footer>"""


PAGES = {"home": home, "about": about, "service": service, "work": work, "clients": clients, "contact": contact}
