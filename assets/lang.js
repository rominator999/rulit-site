// The year in the footer is always the current one (like YEAR(TODAY()) in Excel).
(function () {
  var year = new Date().getFullYear();
  document.querySelectorAll("[data-year]").forEach(function (e) {
    if (year > Number(e.textContent)) e.textContent = year;
  });
})();

// First visit to rulit.app/ → the browser's language, if the site has it. A language picked by hand is remembered (this browser only).
(function () {
  var KEY = "rulit-lang", SITE = ["ru", "fr", "es", "ar"];
  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function set(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  document.querySelectorAll("[data-lang]").forEach(function (a) {
    a.addEventListener("click", function () { set(a.getAttribute("data-lang")); });
  });
  if (!(location.pathname === "/" || location.pathname === "/index.html") || get()) return;
  var langs = navigator.languages || [navigator.language || ""];
  for (var i = 0; i < langs.length; i++) {
    var l = String(langs[i]).toLowerCase().slice(0, 2);
    if (l === "en") return;
    if (SITE.indexOf(l) >= 0) { location.replace("/" + l + "/"); return; }
  }
})();
