"""Current: one live wire runs from the hero photo to the last button. A light switch turns the whole site off and on."""
from . import content as C
from .base import faq, filters, form, icon, ongoing, table

KEY, LOGO, THEME = "current", "volt", "#f1f2f3"
FONTS = "family=Familjen+Grotesk:wght@500;600;700&family=Hanken+Grotesk:wght@400;500;600;700"
WIRE = ('<svg class="wire wire--base" aria-hidden="true"><path/></svg><svg class="wire wire--live" aria-hidden="true"><path/></svg>'
        '<svg class="wire wire--hero" aria-hidden="true"><path pathLength="1"/></svg>')
SWITCH = '<button class="sw{0}" type="button" role="switch" aria-checked="true" aria-label="Lights" data-lights><span class="sw__t"><span class="sw__k"><i class="ph ph-lightning" aria-hidden="true"></i></span></span>{1}</button>'


def disc(p, photo, alt, extra=""):
    return f'<div class="orb"><div class="orb__pic" data-disc>{p.img(photo, alt, sizes="(max-width:900px) 90vw, 50vw", eager=True)}</div>{extra}</div>'


def head(p, title, lead, photo, alt, extra=""):
    return f'{WIRE}<section class="hero hero--in"><div class="wrap"><div class="copy"><h1>{title}</h1><p class="lead">{lead}</p>{extra}</div></div>{disc(p, photo, alt)}</section>'


def end(p, title="Switch on your project."):
    return f"""<section class="sec end" data-wire="left"><div class="wrap end__in"><a class="lamp" href="{p.url("contact")}" data-wire-end>Get a quote{icon("ph-arrow-right")}</a><div><h2>{title}</h2><p class="lead">Free, itemised quote in under 24&nbsp;hours.</p><div class="row">{p.call()}</div></div></div></section>"""


def quote(i):
    q, who, role = C.QUOTES[i]
    return f'<figure class="quote"><blockquote>{q}</blockquote><figcaption>{who}, {role}</figcaption></figure>'


def steps(items):
    lis = "".join(f'<li>{icon(x[2]) if len(x) > 2 else "<i></i>"}<div><h3>{x[0]}</h3><p>{x[1]}</p></div></li>' for x in items)
    return f'<ol class="steps{"" if len(items[0]) > 2 else " steps--plain"}">{lis}</ol>'


def home(p):
    words = ["homes.", "offices.", "hotels.", "factories.", "homes."]
    rows = "".join(f'<li><a href="{p.url("service", "#" + k)}" data-pic="{i}"><h3>{n}</h3><p>{s}</p>{icon("ph-arrow-right")}</a></li>' for i, (k, n, s, *_r) in enumerate(C.SERVICES))
    pics = "".join(p.img(ph, "", "on" if i == 0 else "", sizes="45vw") for i, (_, _, _, _, ph, *_r) in enumerate(C.SERVICES))
    return f"""{WIRE}
<section class="hero"><div class="wrap"><div class="copy">
  <h1><span class="l">Wired right for</span> <span class="cycle" aria-hidden="true">{"".join(f"<span>{w}</span>" for w in words)}</span><span class="vh">homes, offices, hotels and factories.</span></h1>
  <p class="lead">Electrical, IT and infrastructure contracting across Bengaluru since 2004, from first drawing to final switch&#8209;on.</p>
  <div class="row">{p.quote()}{p.call()}</div></div></div>
  {disc(p, "warehouse-lighting", "Warehouse lit by high-bay fittings", SWITCH.format(" sw--big", '<span data-lights-label>Lights on</span>'))}
</section>

<section class="sec" data-wire="left"><div class="wrap feed"><div><h2 class="big">What we connect</h2><ul class="rows">{rows}</ul></div><div class="feed__pic" aria-hidden="true">{pics}</div></div></section>

<section class="sec" data-wire="right"><div class="wrap"><h2 class="big">Light changes the room.</h2><p class="lead">Drag across to switch the lounge on.</p>
  <div class="dim" style="--x:42%">{p.img("work-lounge", "Lounge interior with its lights on", sizes="100vw")}<div class="dim__off">{p.img("work-lounge", "", sizes="100vw")}</div><span class="dim__bar">{icon("ph-arrows-horizontal")}</span><input type="range" min="0" max="100" value="42" aria-label="Lights on across the room, percent"></div></div></section>

<section class="band"><div class="wrap band__in"><p class="band__big">{C.DONE} projects completed. {len(C.ONGOING)} more on site.</p><div><p>{", ".join(C.CLIENTS[:10])} and many more.</p><a class="btn" href="{p.url("clients")}">See all projects {icon("ph-arrow-right")}</a></div></div></section>

<section class="sec" data-wire="center"><div class="wrap"><h2 class="big big--mid">How a job runs</h2>{steps(C.PROCESS)}</div></section>

<section class="sec" data-wire="right"><div class="wrap ask"><div><h2 class="mid">Common questions</h2>{faq(C.FAQ[:4])}</div>{quote(0)}</div></section>
{end(p)}"""


def about(p):
    prom = "".join(f"<li>{icon(i)}<h3>{t}</h3><p>{d}</p></li>" for t, d, i in C.PROMISES)
    return f"""{head(p, "Electrical problem solvers.", "An engineering, procurement and contracting company, working from Bengaluru since 2004.", "hero-panel", "Electrician wiring a distribution panel")}
<section class="sec" data-wire="left"><div class="wrap say"><p class="say__big">Benaka is a solutions-based company with a young, energetic team, known for finishing on time and within budget with an outstanding safety record.</p><p class="lead">Our electrical design targets efficient use of power and leaves room for future growth. We draft for general contractors, builders, architects, engineering firms, project management consultants and interior designers.</p></div></section>
<section class="sec" data-wire="center"><div class="wrap"><h2 class="big big--mid">One line from design to upkeep</h2>{steps(C.LIFECYCLE)}</div></section>
<section class="band"><div class="wrap"><h2>Our mission</h2><p class="band__big">{C.MISSION}</p></div></section>
<section class="sec" data-wire="right"><div class="wrap"><ul class="prom">{prom}</ul></div></section>
{end(p, "Put us on your next project.")}"""


def service(p):
    arts = "".join(f'<article id="{k}"><div class="wake">{p.img(ph, alt, sizes="100vw")}</div><h2>{n}</h2><p>{t}</p><ul>{"".join(f"<li>{x}</li>" for x in inc)}</ul></article>' for k, n, _, t, ph, alt, inc, _ in C.SERVICES)
    caps = "".join(f"<li>{icon(i)}{t}</li>" for t, i in C.CAPS)
    return f"""{head(p, "Everything on one circuit.", "Six kinds of building, plus the design and calculation work behind them.", "switchgear", "Switchgear in a panel room", f'<div class="row">{p.quote()}</div>')}
<section class="sec" data-wire="left"><div class="wrap arts">{arts}</div></section>
<section class="sec" data-wire="right"><div class="wrap"><h2 class="big">Design and engineering</h2><p class="lead">Drawings and calculations for contractors, architects, consultants and builders.</p><ul class="caps">{caps}</ul></div></section>
{end(p, "Tell us what needs power.")}"""


def work(p):
    figs = "".join(f'<figure><div class="wake">{p.img(ph, alt, sizes="(max-width:900px) 100vw, 50vw")}</div><figcaption>{cap}</figcaption></figure>' for ph, alt, cap, _ in C.WORK)
    return f"""{head(p, "Switched on and in use.", f"A look at interiors, warehouses and panel rooms. All {C.DONE} completed projects are on the Clientele page.", "work-cafe", "Cafe interior with globe pendants", f'<div class="row"><a class="btn btn--ghost" href="{p.url("clients")}">See all projects {icon("ph-arrow-right")}</a></div>')}
<section class="sec" data-wire="left"><div class="wrap shots">{figs}</div></section>
<section class="sec" data-wire="right"><div class="wrap">{quote(1)}</div></section>
{end(p, "Light up a space like these.")}"""


def clients(p):
    return f"""{head(p, "Connected to good company.", f"{C.DONE} completed projects for offices, labs, hotels, hospitals and showrooms.", "work-bar", "Bar with feature lighting")}
<section class="sec" data-wire="left"><div class="wrap"><h2 class="big">Completed projects</h2>{filters("filters", lambda g, n: '<i class="mini" aria-hidden="true"></i>')}{table()}</div></section>
<section class="band"><div class="wrap band__in"><h2 class="band__big">Live on site now</h2>{ongoing()}</div></section>
<section class="sec" data-wire="right"><div class="wrap ask">{quote(0)}{quote(1)}</div></section>
{end(p, "Add your name to the list.")}"""


def contact(p):
    return f"""<section class="sec contact-sec"><div class="wrap contact"><div><h1>Let's get you connected.</h1><p class="lead">Free quote in under 24&nbsp;hours. A short description is enough to begin.</p><a class="tel" href="tel:{C.TEL}">{C.PHONE}</a>
<dl><dt>Email</dt><dd><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></dd><dt>WhatsApp</dt><dd><a href="{C.WA}" target="_blank" rel="noopener">Message us</a></dd><dt>Open</dt><dd>{C.HOURS}</dd><dt>Office</dt><dd>{"<br>".join(C.ADDRESS)}<br><a href="{C.MAP}" target="_blank" rel="noopener">Open in Maps</a></dd></dl></div>
<div class="formcard">{form(p)}</div></div></section>"""


def footer(p):
    return f"""<footer class="foot"><div class="wrap foot__in"><div>{p.logo(True)}<p>Electrical, IT and infrastructure contracting in Bengaluru since 2004.</p></div><nav aria-label="Footer">{p.nav()}</nav>
<div><a href="tel:{C.TEL}">{C.PHONE}</a><a href="mailto:{C.EMAIL}">{C.EMAIL}</a><address>{"<br>".join(C.ADDRESS)}</address></div><p class="foot__c">&copy; 2026 {C.SITE}</p></div></footer>"""


def SCRIPT(p):
    return """<script>
(() => {
  // Lights: one switch for the whole site. Light is the default; the choice is remembered on this device.
  const root = document.documentElement, store = { get: () => { try { return localStorage.getItem("lights"); } catch { return null; } }, set: (v) => { try { localStorage.setItem("lights", v); } catch {} } };
  const headSwitch = document.createElement("button");
  headSwitch.className = "sw"; headSwitch.type = "button"; headSwitch.setAttribute("role", "switch"); headSwitch.setAttribute("aria-label", "Lights"); headSwitch.dataset.lights = "";
  headSwitch.innerHTML = '<span class="sw__t"><span class="sw__k"><i class="ph ph-lightning" aria-hidden="true"></i></span></span>';
  document.querySelector(".head__cta").before(headSwitch);
  const lights = (on) => { root.classList.toggle("off", !on); document.querySelectorAll("[data-lights]").forEach((b) => b.setAttribute("aria-checked", on)); const l = document.querySelector("[data-lights-label]"); if (l) l.textContent = on ? "Lights on" : "Lights off"; };
  lights(store.get() !== "off");
  document.querySelectorAll("[data-lights]").forEach((b) => b.addEventListener("click", () => { const on = root.classList.contains("off"); lights(on); store.set(on ? "on" : "off"); }));

  // The wire: measured from the layout, so it always meets the photo, the section edges and the last button.
  const main = document.querySelector("main"), pic = main.querySelector("[data-disc]"), base = main.querySelector(".wire--base path"), live = main.querySelector(".wire--live path"), hero = main.querySelector(".wire--hero path");
  if (pic) {
    const draw = () => {
      const m = main.getBoundingClientRect(), W = main.clientWidth, wrap = main.querySelector(".wrap"), cs = getComputedStyle(wrap), small = W < 900;
      const L = Math.max(small ? 7 : 20, wrap.getBoundingClientRect().left + parseFloat(cs.paddingLeft) - 44), X = { left: L, right: small ? L : W - L, center: small ? L : W / 2 }, q = small ? 12 : 34;
      const h = pic.closest("section").getBoundingClientRect(), hb = h.bottom - m.top, d = pic.getBoundingClientRect(), r = d.width / 2, R = r + (small ? 13 : 30), cx = d.left - m.left + r, cy = d.top - m.top + r, yb = Math.max(cy + R, hb - 30), a = -0.9;
      const fx = Math.max(L + q + 30, cx - R * 1.25);
      hero.setAttribute("d", `M${cx + R * Math.cos(a)} ${cy + R * Math.sin(a)}A${R} ${R} 0 0 1 ${cx} ${cy + R}C${cx - R * .5} ${cy + R} ${fx + R * .7} ${yb} ${fx} ${yb}H${L + q}Q${L} ${yb} ${L} ${yb + q}`);
      let x = L, s = `M${L} ${yb + q}`;
      main.querySelectorAll("[data-wire]").forEach((el) => {
        const n = X[el.dataset.wire], y = el.getBoundingClientRect().top - m.top - (el.previousElementSibling.matches(".band") ? 70 : 0); // turns are hidden behind the yellow band
        if (n !== x) { const k = n > x ? 1 : -1; s += `V${y - q}Q${x} ${y} ${x + k * q} ${y}H${n - k * q}Q${n} ${y} ${n} ${y + q}`; x = n; }
      });
      const e = main.querySelector("[data-wire-end]").getBoundingClientRect(), ey = e.top - m.top + e.height / 2;
      s += `V${ey - q}Q${x} ${ey} ${x + q} ${ey}H${e.left - m.left}`;
      base.setAttribute("d", s); live.setAttribute("d", s);
    };
    new ResizeObserver(draw).observe(main); draw(); document.fonts.ready.then(draw);
  }

  // Service rows change the photo beside them
  const pics = document.querySelectorAll(".feed__pic img");
  document.querySelectorAll("[data-pic]").forEach((a) => ["pointerenter", "focus"].forEach((t) => a.addEventListener(t, () => pics.forEach((i, n) => i.classList.toggle("on", n === +a.dataset.pic)))));
  const dim = document.querySelector(".dim");
  if (dim) dim.querySelector("input").addEventListener("input", (e) => dim.style.setProperty("--x", e.target.value + "%"));
})();
</script>
"""


PAGES = {"home": home, "about": about, "service": service, "work": work, "clients": clients, "contact": contact}
