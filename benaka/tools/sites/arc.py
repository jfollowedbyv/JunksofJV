"""Arc: the logo's swoosh is the one structural line. It cuts photos, carries the services and lifts the process."""
from . import content as C
from .base import faq, filters, form, icon, ongoing, table

KEY, LOGO, THEME = "arc", "brand", "#f7f8fb"
FONTS = "family=Outfit:wght@300;400;500;600;700"

GRAD = '<linearGradient id="g{0}" x1="0" x2="1"><stop offset="0" stop-color="#ff6a13"/><stop offset="1" stop-color="#f9a03f"/></linearGradient>'


def swoosh(i, cls="curve"):
    """Paper-coloured mask above the curve plus the orange crescent along it."""
    return (f'<svg class="{cls}" viewBox="0 0 1000 300" preserveAspectRatio="none" aria-hidden="true"><defs>{GRAD.format(i)}</defs>'
            f'<path class="mask" d="M0 -4 H1000 V36 C700 66 330 188 0 292Z"/><path class="arc" fill="url(#g{i})" d="M0 292C330 188 700 66 1000 36L1000 42C700 100 330 236 0 300Z"/></svg>')


def head(p, title, lead, photo, alt, extra=""):
    return f"""<section class="phead"><div class="wrap phead__in"><h1>{title}</h1><div><p class="lead">{lead}</p>{extra}</div></div>
<div class="stage stage--short">{p.img(photo, alt, eager=True)}{swoosh(1)}</div></section>"""


def climb(items):
    """Steps sitting on a rising curve. y values follow the drawn path."""
    n = len(items)

    def y(x):
        lo, hi = 0, 1
        for _ in range(40):
            t = (lo + hi) / 2
            bx = 3 * (1 - t) ** 2 * t * 330 + 3 * (1 - t) * t * t * 700 + t ** 3 * 1000
            lo, hi = (t, hi) if bx < x else (lo, t)
        return (1 - t) ** 3 * 292 + 3 * (1 - t) ** 2 * t * 188 + 3 * (1 - t) * t * t * 66 + t ** 3 * 36
    lis = "".join(f'<li style="--y:{y((i + .09) / n * 1000):.0f}px"><i class="dot"></i><h3>{t}</h3><p>{d}</p></li>' for i, (t, d, *_) in enumerate(items))
    return f"""<div class="climb" style="--n:{n}"><svg viewBox="0 0 1000 300" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M0 292C330 188 700 66 1000 36"/></svg><ol>{lis}</ol></div>"""


def closer(p, title="Tell us about your space."):
    return f"""<section class="closer">{swoosh(9)}<div class="wrap closer__in"><h2>{title}</h2><div><p>You will have a free, itemised quote in under 24 hours.</p><div class="row">{p.quote("btn btn--navy")}{p.call("btn btn--line")}</div></div></div></section>"""


def quotes(which=0):
    q, who, role = C.QUOTES[which]
    return f'<figure class="quote"><blockquote>{q}</blockquote><figcaption>{who}, {role}</figcaption></figure>'


def home(p):
    fan = "".join(f'<a href="{p.url("service", "#" + k)}"><span class="fan__img">{p.img(ph, alt, sizes="(max-width:860px) 50vw, 25vw")}</span><b>{n}</b><small>{s}</small></a>'
                  for k, n, s, _, ph, alt, _, _ in C.SERVICES)
    trio = [("Build", "Wiring, lighting, panels and networks, installed to standard codes and tested before handover.", "hero-panel", "Electrician wiring a distribution panel"),
            ("Develop", "System design, load calculation, lighting layouts and substation drawings, with room left for growth.", "drawings", "Single-line diagram and lighting layout drawings"),
            ("Grow", "Maintenance, upgrades and 24/7 support after handover, so your building keeps up with you.", "work-cafe", "Finished cafe interior with globe pendants")]
    cards = "".join(f'<article class="card card--{i}"><div><h3>{t}</h3><p>{d}</p></div>{p.img(ph, alt, sizes="(max-width:860px) 100vw, 60vw")}</article>' for i, (t, d, ph, alt) in enumerate(trio))
    return f"""
<section class="hero">
  <div class="wrap hero__in">
    <h1>One partner to <span class="cycle" aria-hidden="true"><span>build.</span><span>develop.</span><span>grow.</span><span>build.</span></span><span class="vh">build, develop and grow.</span></h1>
    <div class="hero__side"><p class="lead">Electrical and IT infrastructure for Bengaluru's homes, offices, hotels and factories, from first drawing to handover.</p>
    <div class="row">{p.quote()}<a class="btn btn--ghost" href="{p.url("service")}">View services</a></div></div>
  </div>
  <div class="stage">{p.img("warehouse-lighting", "Warehouse lit with high-bay fittings", "s0", eager=True)}{p.img("drawings", "", "s1")}{p.img("work-floor", "", "s2")}{swoosh(1)}
    <div class="badge" aria-hidden="true"><svg viewBox="0 0 200 200"><defs><path id="ring" d="M100 100m-74 0a74 74 0 1 1 148 0a74 74 0 1 1-148 0"/></defs><text textLength="455"><textPath href="#ring" textLength="455">BUILD • DEVELOP • GROW • SINCE 2004 • </textPath></text></svg>{p.img("mark-brand")}</div>
  </div>
</section>

<section class="sec"><div class="wrap">
  <h2 class="big">Six kinds of building, one team on the job.</h2>
  <div class="fan">{fan}{swoosh(2)}</div>
</div></section>

<section class="sec sec--stack"><div class="wrap stack">{cards}</div></section>

<section class="sec"><div class="wrap track">
  <div class="track__n"><b>{C.DONE}</b><span>projects completed,<br>{len(C.ONGOING)} more on site now</span></div>
  <div><p class="names">{", ".join(C.CLIENTS[:-1])} and {C.CLIENTS[-1]}.</p>
  <a class="link" href="{p.url("clients")}">See the full project record {icon("ph-arrow-right")}</a></div>
</div></section>

<section class="sec sec--tint"><div class="wrap"><h2 class="big">From your call to a tested handover.</h2>{climb(C.PROCESS)}</div></section>

<section class="sec"><div class="wrap qa"><div>{quotes(0)}</div><div><h2>Common questions</h2>{faq(C.FAQ[:4])}</div></div></section>
{closer(p)}"""


def about(p):
    prom = "".join(f"<li>{icon(i)}<h3>{t}</h3><p>{d}</p></li>" for t, d, i in C.PROMISES)
    return f"""{head(p, "Problem solvers since 2004.", "We are an engineering, procurement and contracting company, working for public and private limited companies across Karnataka and beyond.", "switchgear", "Switchgear panel room")}
<section class="sec"><div class="wrap split"><h2 class="big">A full spectrum of services, ready for the difficult jobs.</h2><div class="prose">
<p>Benaka is a solutions-based company with a young, energetic team and the technical strength to take on demanding assignments. We are known for finishing on time and within budget, with an outstanding safety record.</p>
<p>Our electrical design targets efficient use of power and leaves room for future growth. We draft for general contractors, builders, architects, engineering firms, project management consultants and interior designers.</p></div></div></section>
<section class="sec sec--tint"><div class="wrap"><h2 class="big">We stay for the whole life of the project.</h2>{climb(C.LIFECYCLE)}</div></section>
<section class="mission"><div class="wrap"><h2>Our mission</h2><p>{C.MISSION}</p></div></section>
<section class="sec"><div class="wrap"><ul class="trio">{prom}</ul></div></section>
{closer(p)}"""


def service(p):
    arts = "".join(f'<article id="{k}">{p.img(ph, alt, sizes="(max-width:860px) 100vw, 45vw")}<h2>{n}</h2><p>{t}</p><ul>{"".join(f"<li>{x}</li>" for x in inc)}</ul></article>'
                   for k, n, _, t, ph, alt, inc, _ in C.SERVICES)
    caps = "".join(f"<li>{icon(i)}{t}</li>" for t, i in C.CAPS)
    return f"""{head(p, "Electrical and IT for every building.", "Six sectors, handled by one team from first drawing to maintenance.", "hero-panel", "Electrician wiring a distribution panel", f'<div class="row">{p.quote()}</div>')}
<section class="sec"><div class="wrap offers">{arts}</div></section>
<section class="sec sec--tint"><div class="wrap split"><div><h2 class="big">Design and engineering</h2><p class="lead">Drawings and calculations for contractors, architects, consultants and builders.</p></div><ul class="caps">{caps}</ul></div></section>
{closer(p, "Not sure what you need? Ask us.")}"""


def work(p):
    figs = "".join(f'<figure>{p.img(ph, alt, sizes="(max-width:860px) 100vw, 60vw")}<figcaption>{cap}</figcaption></figure>' for ph, alt, cap, _ in C.WORK)
    return f"""{head(p, "Spaces we have wired and lit.", "From cafe interiors to panel rooms. The full list of completed projects is on the Clientele page.", "factory-dock", "Factory loading dock", f'<a class="link" href="{p.url("clients")}">See all {C.DONE} projects {icon("ph-arrow-right")}</a>')}
<section class="sec"><div class="wrap gallery">{figs}</div></section>
<section class="sec sec--tight"><div class="wrap">{quotes(1)}</div></section>
{closer(p, "Have a space like these?")}"""


def clients(p):
    return f"""{head(p, f"{C.DONE} projects, and the names behind them.", "Offices, labs, hotels, hospitals and showrooms completed by our team.", "work-lounge", "Finished lounge interior")}
<section class="sec"><div class="wrap"><div class="rec-top"><h2 class="big">Completed projects</h2>{filters()}</div>{table()}</div></section>
<section class="sec sec--tint"><div class="wrap split"><h2 class="big">On site now</h2>{ongoing()}</div></section>
<section class="sec"><div class="wrap duo">{quotes(0)}{quotes(1)}</div></section>
{closer(p, "Put your project on this list.")}"""


def contact(p):
    return f"""<section class="phead phead--plain"><div class="wrap phead__in"><h1>Get a free quote in 24 hours.</h1><p class="lead">Tell us about the space. A short description is enough to begin.</p></div></section>
<section class="sec sec--tight"><div class="wrap contact"><div class="formcard">{form(p)}</div>
<div class="lines"><a class="tel" href="tel:{C.TEL}">{C.PHONE}</a>
<dl><dt>Email</dt><dd><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></dd><dt>WhatsApp</dt><dd><a href="{C.WA}" target="_blank" rel="noopener">Message us</a></dd><dt>Open</dt><dd>{C.HOURS}</dd><dt>Office</dt><dd>{"<br>".join(C.ADDRESS)}<br><a href="{C.MAP}" target="_blank" rel="noopener">Open in Maps</a></dd></dl></div></div></section>"""


def footer(p):
    return f"""<footer class="foot"><div class="wrap foot__in"><div>{p.logo(True)}<p>One partner to build, develop and grow. Serving Bengaluru since 2004.</p></div>
<nav aria-label="Footer">{p.nav()}</nav><address>{"<br>".join(C.ADDRESS)}<br>{C.HOURS}</address>
<div class="foot__c"><a href="tel:{C.TEL}">{C.PHONE}</a><a href="mailto:{C.EMAIL}">{C.EMAIL}</a><a href="{C.WA}" target="_blank" rel="noopener">WhatsApp</a></div></div>
<div class="wrap foot__base">&copy; 2026 {C.SITE}</div></footer>"""


PAGES = {"home": home, "about": about, "service": service, "work": work, "clients": clients, "contact": contact}
