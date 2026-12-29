// Behaviour shared by all five designs: menu, enquiry form, project filter.
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];

const menu = $(".menu"), drawer = $("#drawer");
const setMenu = (open) => {
  drawer.hidden = !open;
  menu.setAttribute("aria-expanded", open);
  menu.firstElementChild.className = open ? "ph ph-x" : "ph ph-list";
  document.body.style.overflow = open ? "hidden" : "";
};
menu.addEventListener("click", () => setMenu(drawer.hidden));
addEventListener("keydown", (e) => { if (e.key === "Escape" && !drawer.hidden) { setMenu(false); menu.focus(); } });
matchMedia("(min-width: 1081px)").addEventListener("change", (e) => e.matches && setMenu(false));

// Project record: one sector at a time
const status = $("[data-filter-status]"), rows = $$(".record tbody tr"), chips = $$("[data-filter]");
chips.forEach((b) => b.addEventListener("click", () => {
  const f = b.dataset.filter;
  chips.forEach((c) => c.setAttribute("aria-pressed", c === b));
  rows.forEach((r) => (r.hidden = f !== "all" && r.dataset.g !== f));
  status.textContent = `Showing ${rows.filter((r) => !r.hidden && !("head" in r.dataset)).length} projects`;
}));

// Enquiry form: checks the fields, then hands the request to the visitor's email app.
// To send directly instead, replace the location.href line with a fetch() to a form service.
const form = $("form[data-enquiry]");
if (form) {
  const picked = (new URLSearchParams(location.search).get("service") || "").split(",").filter(Boolean);
  const sel = form.elements.Service;
  if (picked.length === 1) sel.value = picked[0];
  if (picked.length > 1) {
    sel.value = "several";
    form.elements.Message.value = "Services: " + picked.map((k) => $(`option[value="${CSS.escape(k)}"]`, sel)?.textContent).filter(Boolean).join(", ") + ".\n";
  }
  const check = (el) => {
    const bad = !el.checkValidity() || (el.required && !el.value.trim());
    el.closest(".field").classList.toggle("bad", bad);
    el.setAttribute("aria-invalid", bad);
    return !bad;
  };
  const fields = $$("input, select, textarea", form);
  fields.forEach((el) => el.addEventListener("input", () => el.closest(".field").classList.contains("bad") && check(el)));
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const bad = fields.filter((el) => !check(el));
    if (bad.length) return bad[0].focus();
    const service = sel.selectedOptions[0].textContent;
    const lines = fields.filter((el) => el.value.trim()).map((el) => `${el.name}: ${el === sel ? service : el.value}`);
    location.href = `mailto:ganesh@benakaelectricals.com?subject=${encodeURIComponent("Website enquiry: " + service)}&body=${encodeURIComponent(lines.join("\n"))}`;
    $(".form__done", form).hidden = false;
  });
}
