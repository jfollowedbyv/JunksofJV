"""Panel: every page is a distribution board. Tiles are the modules, breakers are the controls."""
from . import content as C
from .base import faq, form, icon, ongoing, table

KEY, LOGO, THEME = "panel", "panel", "#e9eeea"
FONTS = "family=Unbounded:wght@500;600&family=Instrument+Sans:wght@400;500;600;700"
LEVER = '<span class="mod" aria-hidden="true"><span class="mod__s"><span class="mod__l"></span></span><span class="mod__led"></span></span>'


def pic(p, photo, alt, cls="", eager=False, sizes="(max-width:900px) 100vw, 45vw"):
    return f'<div class="tile pic {cls}">{p.img(photo, alt, sizes=sizes, eager=eager)}</div>'


def head(p, title, lead, photo, alt, side, extra=""):
    return f"""<section class="top"><div class="tile top__t"><h1>{title}</h1><div><p class="lead">{lead}</p>{extra}</div></div>{pic(p, photo, alt, eager=True)}<div class="tile dark fact">{side}</div></section>"""


def rail(items, title):
    lis = "".join(f'<li>{icon(x[2]) if len(x) > 2 else ""}<h3>{x[0]}</h3><p>{x[1]}</p></li>' for x in items)
    return f'<section class="tile dark rail"><h2>{title}</h2><ol style="--n:{len(items)}">{lis}</ol></section>'


def closer(p, title="Ready to power up?"):
    return f"""<section class="tile mint closer"><h2>{title}</h2><div><p>Free, itemised quote in under 24&nbsp;hours.</p><div class="row">{p.quote("btn btn--dark")}{p.call("btn btn--line")}</div></div><a class="main-sw" href="{p.url("contact")}" tabindex="-1" aria-hidden="true"><span></span></a></section>"""


def quote(i, cls="tile"):
    q, who, role = C.QUOTES[i]
    return f'<figure class="{cls} quote"><blockquote>{q}</blockquote><figcaption>{who}<br>{role}</figcaption></figure>'


def home(p):
    mcbs = "".join(f'<button class="mcb" type="button" aria-pressed="false" data-key="{k}">{LEVER}<span>{n}</span></button>' for k, n, *_ in C.SERVICES)
    svc = "".join(f'<a class="tile svc svc--{k}" href="{p.url("service", "#" + k)}">{p.img(ph, "", sizes="(max-width:900px) 100vw, 50vw") if k not in ("residential", "factory") else icon(ic)}<div><h3>{n}</h3><p>{s}</p></div></a>'
                  for k, n, s, _, ph, _a, _i, ic in C.SERVICES)
    labels = "".join(f"<li>{c}</li>" for c in C.CLIENTS)
    return f"""<div class="wrap board">
<section class="hero">
  <div class="tile intro"><h1><span>One team.</span> <span><em>Every</em> circuit.</span></h1><div><p class="lead">Electrical, IT and infrastructure contracting for Bengaluru homes, offices, hotels and factories since 2004.</p><div class="row">{p.quote()}{p.call()}</div></div></div>
  {pic(p, "hero-panel", "Electrician wiring a distribution panel", "hero__a", True)}
  <div class="tile dark fact"><b>20+</b><p>years wiring Bengaluru, since 2004</p></div>
  {pic(p, "network-rack", "Structured cabling in a network rack", "hero__b", True)}
  <div class="tile dark builder" data-builder="{p.url("contact")}"><div><h2>Build your quote</h2><p role="status">Flip on what you need.</p></div><div class="mcbs">{mcbs}</div>{p.quote("btn btn--main", "Get a quote")}</div>
</section>
<h2 class="big">Six circuits we look after</h2>
<section class="svcs">{svc}</section>
{rail(C.PROCESS, "From your call to a tested handover")}
<section class="trust"><div class="tile dark fact fact--big"><b>{C.DONE}</b><p>projects completed, {len(C.ONGOING)} more on site now</p><a class="btn btn--main" href="{p.url("clients")}">See all projects {icon("ph-arrow-right")}</a></div><ul class="labels" aria-label="Clients">{labels}</ul></section>
<section class="ask">{quote(0, "tile mint")}<div class="tile qa"><h2>Common questions</h2>{faq(C.FAQ[:4])}</div>{pic(p, "work-cafe", "Cafe interior with globe pendants")}</section>
{closer(p)}</div>"""


def about(p):
    a, b, c = C.PROMISES
    return f"""<div class="wrap board">{head(p, "We are problem solvers.", "An engineering, procurement and contracting company for public and private limited companies.", "switchgear", "Switchgear in a panel room", "<b>2004</b><p>the year we started in Bengaluru</p>")}
<section class="two"><div class="tile"><h2 class="mid">On time, within budget, and safe.</h2></div><div class="tile prose"><p>Benaka is a solutions-based company with a young, energetic team and the technical strength to take on demanding assignments.</p><p>Our electrical design targets efficient use of power and leaves room for future growth. We draft for general contractors, builders, architects, engineering firms, project management consultants and interior designers.</p></div></section>
{rail(C.LIFECYCLE, "We cover the full project life cycle")}
<section class="mission">{pic(p, "drawings", "Single-line diagrams on a desk")}<div class="tile mint"><h2>Our mission</h2><p>{C.MISSION}</p></div></section>
<section class="prom"><div class="tile">{icon(a[2])}<div><h3>{a[0]}</h3><p>{a[1]}</p></div></div><div class="tile dark">{icon(b[2])}<div><h3>{b[0]}</h3><p>{b[1]}</p></div></div><div class="tile">{icon(c[2])}<div><h3>{c[0]}</h3><p>{c[1]}</p></div></div></section>
{closer(p, "Bring us your next job.")}</div>"""


def service(p):
    arts = "".join(f'<article class="tile" id="{k}">{p.img(ph, alt, sizes="(max-width:900px) 100vw, 58vw")}<div class="arts__t"><h2>{n}</h2><p>{t}</p><ul>{"".join(f"<li>{x}</li>" for x in inc)}</ul></div></article>' for k, n, _, t, ph, alt, inc, _ in C.SERVICES)
    caps = "".join(f"<li>{icon(i)}<h3>{t}</h3></li>" for t, i in C.CAPS)
    return f"""<div class="wrap board">{head(p, "What we install and maintain.", "Six kinds of building, plus the design work behind them.", "factory-dock", "Factory loading dock", "<b>24/7</b><p>support after we hand over</p>", f'<div class="row">{p.quote()}</div>')}
<section class="arts">{arts}</section>
<section class="tile dark rail rail--caps"><h2>Design and engineering</h2><ol style="--n:6">{caps}</ol></section>
{closer(p, "Not sure what you need?")}</div>"""


def work(p):
    figs = "".join(f'<figure class="tile">{p.img(ph, alt, sizes="(max-width:900px) 100vw, 50vw")}<figcaption>{cap}</figcaption></figure>' for ph, alt, cap, _ in C.WORK)
    return f"""<div class="wrap board">{head(p, "Powered by our team.", "Interiors, warehouses and panel rooms we have wired and lit.", "work-lounge", "Lounge interior", f"<b>{C.DONE}</b><p>projects completed to date</p>", f'<div class="row"><a class="btn btn--ghost" href="{p.url("clients")}">See all projects {icon("ph-arrow-right")}</a></div>')}
<section class="shots">{figs}</section>{quote(1, "tile wide")}{closer(p, "Have a space to power?")}</div>"""


def clients(p):
    btn = [("All", C.DONE, "all")] + [(g, sum(1 for x in C.PROJECTS if x[5] == g), g) for g in C.GROUPS]
    f = "".join(f'<button type="button" class="mcb" data-filter="{v}" aria-pressed="{"true" if v == "all" else "false"}">{LEVER}<span>{g} <small>{n}</small></span></button>' for g, n, v in btn)
    return f"""<div class="wrap board">{head(p, "Who we have wired for.", "Offices, labs, hotels, hospitals and showrooms, mostly in Bengaluru.", "work-floor", "Open office floor", f"<b>{C.DONE}</b><p>projects completed, {len(C.ONGOING)} on site now</p>")}
<section class="tile dark sectors"><h2>Completed projects</h2><div class="mcbs mcbs--7" role="group" aria-label="Filter projects by sector">{f}</div></section>
{table("record cards")}
<section class="tile dark live"><h2>On site now</h2>{ongoing()}</section>
<section class="ask ask--2">{quote(0, "tile mint")}{quote(1)}</section>
{closer(p, "Add your project here.")}</div>"""


def contact(p):
    return f"""<div class="wrap board"><section class="cbox"><div class="tile cbox__h"><h1>Tell us what you need.</h1><p class="lead">You will have a free quote in under 24&nbsp;hours.</p></div>
<div class="tile cbox__f">{form(p)}</div>
<a class="tile mint cbox__p" href="tel:{C.TEL}">{icon("ph-phone")}<span><small>Call us</small><b>{C.PHONE}</b></span></a>
<div class="tile dark cbox__a">{icon("ph-map-pin")}<address>{"<br>".join(C.ADDRESS)}</address><a href="{C.MAP}" target="_blank" rel="noopener">Open in Maps</a></div>
<div class="tile cbox__m"><p><a href="mailto:{C.EMAIL}">{C.EMAIL}</a><br><a href="{C.WA}" target="_blank" rel="noopener">Message us on WhatsApp</a></p><p>{C.HOURS}</p></div></section></div>"""


def footer(p):
    return f"""<footer class="wrap foot"><div class="tile dark">{p.logo(True)}<p>Electrical, IT and infrastructure contracting since 2004.</p></div><nav class="tile" aria-label="Footer">{p.nav()}</nav>
<div class="tile foot__c"><p><a href="tel:{C.TEL}">{C.PHONE}</a><br><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></p><address>{"<br>".join(C.ADDRESS)}</address><p>&copy; 2026 {C.SITE}</p></div></footer>"""


def SCRIPT(p):
    if p.key != "home":
        return ""
    return """<script>
// Quote builder: a quick lamp test on load, then flip on the services you need. The choice travels to the contact form.
(() => {
  const b = document.querySelector("[data-builder]"), mcbs = [...b.querySelectorAll(".mcb")], cta = b.querySelector("a.btn"), note = b.querySelector("[role=status]"), icon = cta.querySelector("i");
  let touched = false;
  const flip = (m, on) => m.setAttribute("aria-pressed", on);
  const sync = () => {
    const on = mcbs.filter((m) => m.getAttribute("aria-pressed") === "true");
    cta.href = b.dataset.builder + (on.length ? "?service=" + on.map((m) => m.dataset.key).join(",") : "");
    note.textContent = on.length ? `${on.length} of ${mcbs.length} selected.` : "Flip on what you need.";
    cta.firstChild.textContent = on.length ? `Quote for ${on.length} ` : "Get a quote ";
  };
  mcbs.forEach((m) => m.addEventListener("click", () => { if (!touched) { touched = true; mcbs.forEach((x) => x !== m && flip(x, false)); flip(m, false); } flip(m, m.getAttribute("aria-pressed") !== "true"); sync(); }));
  if (!matchMedia("(prefers-reduced-motion: reduce)").matches) mcbs.forEach((m, i) => { setTimeout(() => touched || flip(m, true), 700 + i * 130); setTimeout(() => touched || flip(m, false), 2300 + i * 90); });
})();
</script>
"""


PAGES = {"home": home, "about": about, "service": service, "work": work, "clients": clients, "contact": contact}
