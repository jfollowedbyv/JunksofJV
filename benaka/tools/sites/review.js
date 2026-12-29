// Review bar for comparing the five designs on the same page. Left out of the exported site.
(() => {
  const me = document.currentScript.dataset, up = me.page === "home" ? "../" : "../../";
  const folder = { home: "", about: "about-us/", service: "our-service/", work: "our-work/", clients: "clientele/", contact: "contact-us/" }[me.page];
  const bar = document.createElement("nav");
  bar.className = "review"; bar.setAttribute("aria-label", "Compare designs");
  bar.innerHTML = `<style>.review{position:fixed;z-index:80;left:50%;bottom:14px;translate:-50% 0;display:flex;padding:5px;border-radius:10px;background:#15171c;color:#fff;font:500 13px/1 system-ui,sans-serif;box-shadow:0 12px 30px -12px rgba(0,0,0,.5)}.review a{padding:9px 12px;border-radius:7px}.review a:hover{background:#30343d}.review a[aria-current]{background:#fff;color:#15171c}@media print{.review{display:none}}</style>` +
    ["Arc", "Orbit", "Current", "Panel", "Volt"].map((n) => `<a href="${up}${n.toLowerCase()}/${folder}index.html"${n.toLowerCase() === me.design ? ' aria-current="true"' : ""}>${n}</a>`).join("");
  document.body.append(bar);
})();
