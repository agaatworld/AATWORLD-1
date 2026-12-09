/* Google Analytics 4 (owner's ID G-BP91RWEZGS, Dec 2026).
   Kept in its own file because the Content-Security-Policy allows no inline scripts.
   The site is one page with #routes, so a page_view is sent on load and on every route change
   (automatic page views are off to avoid counting twice). */
(function (W, D) {
  var ID = "G-BP91RWEZGS";
  if (/^(localhost|127\.)/.test(location.hostname)) return;   /* no counting while testing */
  if (W.top !== W.self) return;   /* the magazine opened inside the site: the site already counted this visit */
  var s = D.createElement("script"); s.async = true; s.src = "https://www.googletagmanager.com/gtag/js?id=" + ID; D.head.appendChild(s);
  W.dataLayer = W.dataLayer || [];
  function gtag() { W.dataLayer.push(arguments); }
  W.gtag = W.gtag || gtag;
  gtag("js", new Date());
  gtag("config", ID, { send_page_view: false });
  var last = "";
  function pv() {
    var where = location.pathname + location.hash; if (where === last) return; last = where;
    setTimeout(function () { gtag("event", "page_view", { page_location: location.href, page_path: where, page_title: D.title }); }, 300);   /* after the page title is set */
  }
  pv(); W.addEventListener("hashchange", pv);
})(window, document);
