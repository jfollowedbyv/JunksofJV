// Review-only concept switcher (not part of the design).
const pages = [["v3-arc.html", "Arc"], ["v4-orbit.html", "Orbit"], ["v6-current.html", "Current"], ["v7-panel.html", "Panel"], ["v8-volt.html", "Volt"]];
const here = location.pathname.split("/").pop() || "v3-arc.html";
document.querySelector(".switcher").innerHTML = "<span>Concept</span>" +
  pages.map(([href, name]) => `<a href="${href}"${href === here ? ' aria-current="page"' : ""}>${name}</a>`).join("");
