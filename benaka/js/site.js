// Sri Benaka Electricals - site behaviour (no dependencies).
const root = document.documentElement;
const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;


// Header: solid background once the page has scrolled past the top sentinel.
const head = document.querySelector(".site-head");
const sentinel = document.querySelector("[data-top-sentinel]");
if (head && sentinel) {
  new IntersectionObserver(([e]) => head.classList.toggle("is-solid", !e.isIntersecting)).observe(sentinel);
}

// Mobile menu
const menuBtn = document.querySelector(".menu-btn");
menuBtn?.addEventListener("click", () => {
  const open = root.classList.toggle("menu-open");
  menuBtn.setAttribute("aria-expanded", String(open));
  document.body.style.overflow = open ? "hidden" : "";
});
document.querySelectorAll(".mobile-menu a").forEach((a) =>
  a.addEventListener("click", () => {
    root.classList.remove("menu-open");
    document.body.style.overflow = "";
  })
);

// Reveal on enter (also drives the process wire)
const io = new IntersectionObserver(
  (entries) =>
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      e.target.classList.add("is-in");
      io.unobserve(e.target);
    }),
  { threshold: 0.18, rootMargin: "0px 0px -6% 0px" }
);
document.querySelectorAll("[data-reveal], [data-inview]").forEach((el) => io.observe(el));

// Count-up numbers
const countIO = new IntersectionObserver(
  (entries) =>
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      countIO.unobserve(e.target);
      const el = e.target;
      const end = Number(el.dataset.count);
      if (reduce) return void (el.textContent = el.dataset.count);
      const t0 = performance.now();
      const dur = 1400;
      const tick = (t) => {
        const p = Math.min((t - t0) / dur, 1);
        el.textContent = Math.round(end * (1 - Math.pow(1 - p, 4)));
        if (p < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    }),
  { threshold: 0.6 }
);
document.querySelectorAll("[data-count]").forEach((el) => countIO.observe(el));

// Services index: image follows the pointer (desktop with a real hover only)
const list = document.querySelector("[data-svc-list]");
const preview = document.querySelector(".svc-preview");
if (list && preview && window.matchMedia("(hover: hover) and (min-width: 861px)").matches) {
  const imgs = [...preview.querySelectorAll("img")];
  let x = 0, y = 0, cx = 0, cy = 0, raf = 0;
  const loop = () => {
    cx += (x - cx) * 0.16;
    cy += (y - cy) * 0.16;
    preview.style.transform = `translate3d(${cx + 28}px, ${cy - 120}px, 0) rotate(${(x - cx) * 0.03}deg)`;
    raf = Math.abs(x - cx) + Math.abs(y - cy) > 0.3 ? requestAnimationFrame(loop) : 0;
  };
  list.addEventListener("pointermove", (e) => {
    x = e.clientX; y = e.clientY;
    if (!preview.classList.contains("is-on")) { cx = x; cy = y; }
    if (!raf) raf = requestAnimationFrame(loop);
  });
  list.querySelectorAll(".svc-row").forEach((row, i) => {
    row.addEventListener("pointerenter", () => {
      preview.classList.add("is-on");
      imgs.forEach((im, j) => im.classList.toggle("is-on", i === j));
    });
  });
  list.addEventListener("pointerleave", () => preview.classList.remove("is-on"));
}

// Services page: highlight the sector in view
const idx = document.querySelectorAll(".sector-index a");
if (idx.length) {
  const map = new Map([...idx].map((a) => [a.getAttribute("href").slice(1), a]));
  const spy = new IntersectionObserver(
    (entries) =>
      entries.forEach((e) => {
        if (!e.isIntersecting) return;
        idx.forEach((a) => a.classList.remove("is-active"));
        map.get(e.target.id)?.classList.add("is-active");
      }),
    { rootMargin: "-40% 0px -55% 0px" }
  );
  document.querySelectorAll(".sector[id]").forEach((s) => spy.observe(s));
}

// FAQ: one open at a time
document.querySelectorAll(".acc").forEach((acc) => {
  acc.querySelectorAll("details").forEach((d) =>
    d.addEventListener("toggle", () => {
      if (d.open) acc.querySelectorAll("details").forEach((o) => o !== d && (o.open = false));
    })
  );
});

// Contact / call-back forms: validate, then hand off to the visitor's email app.
document.querySelectorAll("form[data-enquiry]").forEach((form) => {
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    let ok = true;
    form.querySelectorAll("[required]").forEach((input) => {
      const field = input.closest(".field");
      const bad = !input.checkValidity() || !input.value.trim();
      field?.classList.toggle("is-bad", bad);
      if (bad && ok) { input.focus(); ok = false; }
    });
    if (!ok) return;
    const data = new FormData(form);
    const lines = [...data.entries()].filter(([, v]) => String(v).trim()).map(([k, v]) => `${k}: ${v}`);
    const subject = encodeURIComponent(`Enquiry from the website${data.get("Service") ? " - " + data.get("Service") : ""}`);
    window.location.href = `mailto:ganesh@benakaelectricals.com?subject=${subject}&body=${encodeURIComponent(lines.join("\n"))}`;
    form.classList.add("is-sent");
  });
  form.querySelectorAll("input, textarea, select").forEach((el) =>
    el.addEventListener("input", () => el.closest(".field")?.classList.remove("is-bad"))
  );
});

document.querySelectorAll("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));
