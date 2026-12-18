// First visit to rulit.app/ with a Russian browser → /ru/. A language picked by hand is remembered (this browser only).
(function () {
  var KEY = "rulit-lang";
  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function set(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  document.querySelectorAll("[data-lang]").forEach(function (a) {
    a.addEventListener("click", function () { set(a.getAttribute("data-lang")); });
  });
  var onRoot = location.pathname === "/" || location.pathname === "/index.html";
  var langs = (navigator.languages || [navigator.language || ""]).join(",").toLowerCase();
  if (onRoot && !get() && /(^|,)ru/.test(langs)) location.replace("/ru/");
})();
