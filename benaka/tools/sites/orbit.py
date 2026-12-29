"""Orbit: everything turns around one circle. Services rotate, process fills a ring, project counts set circle sizes."""
import math

from . import content as C
from .base import faq, filters, form, icon, ongoing, table

KEY, LOGO, THEME = "orbit", "brand", "#f3f7fd"
FONTS = "family=Manrope:wght@400;500;600;700;800"


def rings(cls="rings"):
    return (f'<svg class="{cls}" viewBox="0 0 1000 1000" aria-hidden="true"><defs><linearGradient id="og" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff6a13"/><stop offset="1" stop-color="#f9a03f"/></linearGradient></defs>'
            '<circle class="r-b" cx="500" cy="500" r="452"/><g class="spin"><circle class="r-a" cx="500" cy="500" r="420" transform="rotate(140 500 500)"/></g>'
            '<g class="spin spin--back"><circle class="r-c" cx="500" cy="500" r="486" transform="rotate(200 500 500)"/><circle class="r-n" cx="14" cy="500" r="12" transform="rotate(-20 500 500)"/></g></svg>')


def head(p, title, lead, photo, alt, extra=""):
    return f"""<section class="phead"><div class="wrap"><h1>{title}</h1><p class="lead">{lead}</p>{extra}</div>
<div class="planet">{rings()}<div class="disc">{p.img(photo, alt, sizes="60vw", eager=True)}</div></div></section>"""


def dome(p, title="Ready when you are."):
    return f"""<section class="dome"><div class="dome__in"><h2>{title}</h2><p>Send a short description and get a free quote in under 24&nbsp;hours.</p><div class="row">{p.quote()}{p.call("btn btn--light")}</div></div></section>"""


def quote(i, cls="quote"):
    q, who, role = C.QUOTES[i]
    return f'<figure class="{cls}"><blockquote>{q}</blockquote><figcaption>{who}, {role}</figcaption></figure>'


def wheel(p):
    tabs = "".join(f'<button role="tab" id="t-{k}" aria-controls="s-{k}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}" style="--i:{i}"><span>{icon(ic)}</span><b>{n}</b></button>'
                   for i, (k, n, _, _, _, _, _, ic) in enumerate(C.SERVICES))
    pics = "".join(p.img(ph, "", "on" if i == 0 else "", sizes="(max-width:900px) 70vw, 40vw") for i, (_, _, _, _, ph, *_r) in enumerate(C.SERVICES))
    text = "".join(f'<div role="tabpanel" id="s-{k}" aria-labelledby="t-{k}"{"" if i == 0 else " hidden"}><h3>{n}</h3><p>{t}</p><ul>{"".join(f"<li>{x}</li>" for x in inc)}</ul><a class="btn btn--ghost" href="{p.url("service", "#" + k)}">More on {n if n.startswith("IT") else n.lower()} {icon("ph-arrow-right")}</a></div>'
                   for i, (k, n, _, t, _, _, inc, _) in enumerate(C.SERVICES))
    return f'<div class="wheel" data-wheel><div class="wheel__ring"><div class="wheel__pic">{pics}</div><div class="wheel__tabs" role="tablist" aria-label="Services">{tabs}</div></div><div class="wheel__text">{text}</div></div>'


def bubbles(p, n):
    return '<div class="bubbles">' + "".join(f'<figure>{p.img(ph, alt, sizes="(max-width:900px) 80vw, 40vw")}<figcaption>{cap}</figcaption></figure>' for ph, alt, cap, _ in C.WORK[:n]) + "</div>"


def home(p):
    steps = "".join(f'<li><span class="dial" style="--p:{(i + 1) * 25}"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="56"/><circle class="fill" pathLength="100" cx="60" cy="60" r="56"/></svg>{icon(ic)}</span><h3>{t}</h3><p>{d}</p></li>'
                    for i, (t, d, ic) in enumerate(C.PROCESS))
    return f"""
<section class="hero"><div class="wrap"><div class="copy">
  <h1>From first drawing to <em>final&nbsp;switch&#8209;on</em>.</h1>
  <p class="lead">Electrical, IT and infrastructure contracting for homes, offices, hotels and factories across Bengaluru.</p>
  <div class="row">{p.quote()}{p.call()}</div></div></div>
  <div class="planet">{rings()}<div class="disc">{p.img("factory-dock", "Factory loading dock wired and lit for night work", sizes="70vw", eager=True)}</div>
    <div class="chip chip--a">{icon("ph-calendar-check")}20+ years in Bengaluru</div><div class="chip chip--b">{icon("ph-clock-countdown")}Free quote in under 24 hours</div></div>
</section>

<section class="sec"><div class="wrap"><h2 class="big">Every service, one team at the centre.</h2>{wheel(p)}</div></section>

<section class="sec venn-sec"><div class="wrap venn-wrap">
  <div class="venn"><p class="v1"><b>{C.DONE}</b>projects completed</p><p class="v2"><b>2004</b>the year we began</p><p class="v3"><b>24/7</b>support after handover</p></div>
  <div class="known"><h2>Swiggy, Siemens and Thales have trusted us with their spaces.</h2><p>So have Accenture, Schneider Electric, Diageo, Decathlon, Myntra, Biocon and Apollo Cradle.</p><a class="btn btn--ghost" href="{p.url("clients")}">See all projects {icon("ph-arrow-right")}</a></div>
</div></section>

<section class="sec sec--paper"><div class="wrap"><h2 class="big">Closing the circle on your project.</h2><ol class="dials">{steps}</ol></div></section>

<section class="sec"><div class="wrap">{bubbles(p, 4)}</div></section>

<section class="sec sec--tight"><div class="wrap">{quote(0, "quote quote--big")}</div></section>

<section class="sec sec--tight"><div class="wrap narrow"><h2 class="mid">Questions we hear often</h2>{faq(C.FAQ[:4])}</div></section>
{dome(p)}"""


def about(p):
    n = len(C.LIFECYCLE)
    pts = "".join(f'<li style="--x:{50 + 50 * math.sin(2 * math.pi * i / n):.2f}%;--y:{50 - 50 * math.cos(2 * math.pi * i / n):.2f}%"><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(C.LIFECYCLE))
    prom = "".join(f"<li>{icon(i)}<div><h3>{t}</h3><p>{d}</p></div></li>" for t, d, i in C.PROMISES)
    return f"""{head(p, "One team, every project.", "An engineering, procurement and contracting company, working in Bengaluru since 2004.", "drawings", "Single-line diagrams and a multimeter on a desk")}
<section class="sec"><div class="wrap narrow"><h2 class="big">Problem solvers with a full spectrum of services.</h2><div class="prose"><p>Benaka executes projects for public and private limited companies. We are a solutions-based company with a young, energetic team, known for finishing on time and within budget, with an outstanding safety record.</p><p>Our electrical design targets efficient use of power and leaves room for future growth. We draft for general contractors, builders, architects, engineering firms, project management consultants and interior designers.</p></div></div></section>
<section class="sec sec--paper"><div class="wrap"><div class="cycle"><svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="50"/></svg><p class="cycle__mid"><b>Client satisfaction</b>is what the whole cycle turns around</p><ol>{pts}</ol></div></div></section>
<section class="sec"><div class="wrap moon-wrap"><div class="moon"><h2>Our mission</h2><p>{C.MISSION}</p></div><ul class="prom">{prom}</ul></div></section>
{dome(p, "Bring us your next project.")}"""


def service(p):
    pics = "".join(p.img(ph, "", "on" if i == 0 else "", sizes="45vw") for i, (_, _, _, _, ph, *_r) in enumerate(C.SERVICES))
    arts = "".join(f'<article id="{k}">{p.img(ph, alt, sizes="80vw")}<h2>{n}</h2><p>{t}</p><ul>{"".join(f"<li>{x}</li>" for x in inc)}</ul></article>' for k, n, _, t, ph, alt, inc, _ in C.SERVICES)
    caps = "".join(f"<li>{icon(i)}<span>{t}</span></li>" for t, i in C.CAPS)
    return f"""{head(p, "Six services, one contact.", "Tell us about the building. We plan it, wire it and look after it.", "network-rack", "Structured cabling in a network rack", f'<div class="row">{p.quote()}</div>')}
<section class="sec"><div class="wrap follow" data-follow><div class="follow__pic" aria-hidden="true"><div class="wheel__pic">{pics}</div><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="58"/><circle class="fill" pathLength="100" cx="60" cy="60" r="58"/></svg></div><div class="follow__text">{arts}</div></div></section>
<section class="sec sec--paper"><div class="wrap"><h2 class="big">Design and engineering</h2><p class="lead">Drawings and calculations for contractors, architects, consultants and builders.</p><ul class="chain">{caps}</ul></div></section>
{dome(p, "Not sure what you need?")}"""


def work(p):
    return f"""{head(p, "Work you can walk into.", f"Interiors, warehouses and panel rooms. All {C.DONE} completed projects are listed on the Clientele page.", "work-bar", "Bar with feature lighting", f'<div class="row"><a class="btn btn--ghost" href="{p.url("clients")}">See all projects {icon("ph-arrow-right")}</a></div>')}
<section class="sec"><div class="wrap">{bubbles(p, 8)}</div></section>
<section class="sec sec--tight"><div class="wrap">{quote(1, "quote quote--big")}</div></section>
{dome(p, "Your space could be next.")}"""


def clients(p):
    return f"""{head(p, "The clients we work for.", f"{C.DONE} completed projects across offices, labs, hotels, hospitals and showrooms.", "work-floor", "Open office floor with accent lighting")}
<section class="sec"><div class="wrap"><h2 class="big">Completed projects</h2><p class="lead">Each circle is drawn to the number of projects in that sector. Choose one to filter the list.</p>{filters("filters")}{table()}</div></section>
<section class="sec sec--paper"><div class="wrap"><h2 class="big">In progress</h2>{ongoing()}</div></section>
<section class="sec"><div class="wrap pair">{quote(0)}{quote(1)}</div></section>
{dome(p, "Join the list.")}"""


def contact(p):
    return f"""<section class="sec contact-sec"><div class="wrap contact"><div class="sun"><h1>Let's talk about your project.</h1><p>Free quote in under 24 hours.</p><a class="tel" href="tel:{C.TEL}">{C.PHONE}</a>
<dl><dt>Email</dt><dd><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></dd><dt>WhatsApp</dt><dd><a href="{C.WA}" target="_blank" rel="noopener">Message us</a></dd><dt>Open</dt><dd>{C.HOURS}</dd><dt>Office</dt><dd>{", ".join(C.ADDRESS)}<br><a href="{C.MAP}" target="_blank" rel="noopener">Open in Maps</a></dd></dl></div>
<div class="formcard">{form(p)}</div></div></section>"""


def footer(p):
    return f"""<footer class="foot"><div class="wrap foot__in">{p.logo(True)}<nav aria-label="Footer">{p.nav()}</nav></div>
<div class="wrap foot__in foot__low"><address>{", ".join(C.ADDRESS)}<br>{C.HOURS}</address><p><a href="tel:{C.TEL}">{C.PHONE}</a><br><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></p><p>&copy; 2026 {C.SITE}</p></div></footer>"""


def SCRIPT(p):
    if p.key == "home":
        return """<script>
// Service wheel: tabs that turn the ring so the chosen service faces its text.
(() => {
  const w = document.querySelector("[data-wheel]"), tabs = [...w.querySelectorAll("[role=tab]")], pics = [...w.querySelectorAll(".wheel__pic img")];
  const ring = w.querySelector(".wheel__ring"); let at = 0, turn = 0;
  const go = (i, focus) => {
    let d = i - at; if (d > 3) d -= 6; if (d < -3) d += 6; turn -= d * 60; at = i;
    ring.style.setProperty("--rot", turn + "deg");
    tabs.forEach((t, n) => { const on = n === i; t.setAttribute("aria-selected", on); t.tabIndex = on ? 0 : -1; pics[n].classList.toggle("on", on); document.getElementById(t.getAttribute("aria-controls")).hidden = !on; });
    if (focus) tabs[i].focus({ preventScroll: true });
  };
  tabs.forEach((t, i) => { t.addEventListener("click", () => go(i)); t.addEventListener("keydown", (e) => { const s = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]; if (s) { e.preventDefault(); go((i + s + 6) % 6, true); } }); });
})();
</script>
"""
    if p.key == "service":
        return """<script>
// The round photo follows whichever service is being read, and its ring fills as you go.
(() => {
  const f = document.querySelector("[data-follow]"), arts = [...f.querySelectorAll("article")], pics = [...f.querySelectorAll(".follow__pic img")], ring = f.querySelector(".follow__pic");
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (!e.isIntersecting) return; const i = arts.indexOf(e.target); pics.forEach((x, n) => x.classList.toggle("on", n === i)); ring.style.setProperty("--p", (i + 1) / arts.length * 100); }), { rootMargin: "-48% 0px -48% 0px" });
  arts.forEach((a) => io.observe(a));
})();
</script>
"""
    return ""


PAGES = {"home": home, "about": about, "service": service, "work": work, "clients": clients, "contact": contact}
