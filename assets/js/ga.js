/* Google Analytics 4 (owner's ID G-BP91RWEZGS, Dec 2026).
   Kept in its own file because the Content-Security-Policy allows no inline scripts.
   Site (one page with #routes): a page_view on load and on every route change (automatic page views are off).
   Magazine (issue562 book, also when it is open inside the site): one view per magazine page read,
   titled "Magazine 562 - page N", so the pages appear in Realtime and in Pages and screens.
   Activity events: video_play, contact_whatsapp, contact_phone, contact_email, magazine_pdf. */
(function (W, D) {
  var ID = "G-BP91RWEZGS";
  if (/^(localhost|127\.)/.test(location.hostname)) return;   /* no counting while testing */
  var MAG = /\/issue(\d+)\//.exec(location.pathname);
  var s = D.createElement("script"); s.async = true; s.src = "https://www.googletagmanager.com/gtag/js?id=" + ID; D.head.appendChild(s);
  W.dataLayer = W.dataLayer || [];
  function gtag() { W.dataLayer.push(arguments); }
  W.gtag = W.gtag || gtag;
  gtag("js", new Date());
  gtag("config", ID, { send_page_view: false });
  var last = "";
  function send(where, title) {
    if (where === last) return; last = where;
    gtag("event", "page_view", { page_location: location.origin + where, page_path: where, page_title: title });
  }
  if (MAG) {
    /* the book changes #p-N with history.replaceState (no hashchange event), so watch the address */
    var seen = "";
    var tick = function () {
      var m = /#p-(\d+)/.exec(location.hash), n = m ? +m[1] : 1;
      if (String(n) === seen) return; seen = String(n);
      send("/issue" + MAG[1] + "/#p-" + n, (D.documentElement.lang === "en" ? "Magazine " : "مجلة ") + MAG[1] + " - " + (D.documentElement.lang === "en" ? "page " : "صفحة ") + n);
    };
    setTimeout(tick, 800); setInterval(tick, 1500);
  } else {
    var pv = function () { var where = location.pathname + location.hash; setTimeout(function () { send(where, D.title); }, 900); };   /* after the page title is set */
    pv(); W.addEventListener("hashchange", pv);
  }
  /* what visitors do: videos, WhatsApp / phone / e-mail, the magazine PDF */
  D.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a, [data-act]"); if (!a) return;
    var h = a.getAttribute("href") || "", act = a.getAttribute("data-act") || "";
    if (act === "vid") gtag("event", "video_play", { video_title: (a.getAttribute("aria-label") || "").replace(/^[^:]*:\s*/, "") });
    else if (/wa\.me|whatsapp/i.test(h)) gtag("event", "contact_whatsapp", {});
    else if (/^tel:/i.test(h)) gtag("event", "contact_phone", {});
    else if (/^mailto:/i.test(h)) gtag("event", "contact_email", {});
    else if (/\.pdf(\?|$)/i.test(h)) gtag("event", "magazine_pdf", { file_name: h.split("?")[0].split("/").pop() });
  }, true);
})(window, document);
