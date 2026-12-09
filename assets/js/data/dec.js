/* December 2026 (issue 562): the site moves from issue 561 to 562. Loaded after nov.js, before core.js.
   The magazine is read in issue562/ (page pictures from the owner's PDF AAT-12-2026.pdf). The company, product and logo
   data still come from issue 560, so their "see page" links open the October issue (#flip560-N). */
(function (W) {
  var IS = W.AAT_ISSUE, D = W.AAT_DATA;
  IS.number = 562; IS.month = { en: "December 2026", ar: "ديسمبر 2026" }; IS.pages = 100; IS.cover = "cover-562.jpg";
  D.magazine.issue = 562; D.magazine.month = IS.month;
  D.magazine.cover = { en: "This issue: service and cleaning robots from ALTKAMUL ROBOTICS on the cover, trade and industry news and articles, and advertisers from Asia and the Arab world.",
                       ar: "في هذا العدد: روبوتات الخدمة والتنظيف من شركة التكامل للروبوتات على الغلاف، وأخبار ومقالات التجارة والصناعة، وإعلانات شركات من آسيا والعالم العربي." };
  var X = W.AAT_I18N || {};
  Object.keys(X).forEach(function (l) { Object.keys(X[l]).forEach(function (k) { var v = X[l][k]; if (typeof v === "string" && v.indexOf("561") > -1) X[l][k] = v.replace(/561/g, "562"); }); });
})(window);
