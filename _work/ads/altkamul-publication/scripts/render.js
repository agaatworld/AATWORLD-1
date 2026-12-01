// node render.js <designDir> <outPdf>  - renders publication.html to a PDF and reports overflow/out-of-safe-area text
const { chromium } = require('playwright');
(async () => {
  const [, , dir, out] = process.argv;
  const b = await chromium.launch(); const p = await b.newPage();
  p.on('pageerror', e => console.log('PAGEERROR', e.message));
  p.on('requestfailed', r => console.log('REQFAIL', r.url()));
  await p.goto('file://' + dir + '/publication.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const issues = await p.evaluate(() => {
    const mm = 96 / 25.4, res = [];
    document.querySelectorAll('.page').forEach((pg, i) => {
      const t = pg.querySelector('.trim').getBoundingClientRect(); const odd = pg.classList.contains('odd');
      const safe = { l: t.left + (odd ? 20 : 16) * mm, r: t.right - (odd ? 16 : 20) * mm, t: t.top + 8 * mm, b: t.bottom - 9 * mm };
      pg.querySelectorAll('.trim p, .trim .pname, .trim .ptitle, .trim .psub, .trim h1, .trim .lead, .trim .lead2, .trim .cats div, .trim li, .trim .contact div, .trim .sec-open').forEach(e => {
        const r = e.getBoundingClientRect(); if (!r.width) return;
        if (r.left < safe.l - 1 || r.right > safe.r + 1 || r.bottom > safe.b + 1) res.push(`p${i + 1} OUTSIDE SAFE: ${e.className || e.tagName} "${e.textContent.trim().slice(0, 30)}" bottom=${((r.bottom - t.top) / mm).toFixed(1)}mm`);
      });
      // collisions between text blocks and the footer line
      const f = pg.querySelector('.ftr'); if (f) { const fr = f.getBoundingClientRect();
        pg.querySelectorAll('.trim p,.trim .psub').forEach(e => { const r = e.getBoundingClientRect(); if (r.bottom > fr.top - 2 * mm && r.right > fr.left && r.left < fr.right) res.push(`p${i + 1} NEAR FOOTER: "${e.textContent.slice(0, 25)}" bottom=${((r.bottom - t.top) / mm).toFixed(1)}`); }); }
    });
    return res;
  });
  issues.forEach(x => console.log(x));
  await p.pdf({ path: out, width: '216mm', height: '303mm', printBackground: true, preferCSSPageSize: true });
  await b.close(); console.log('pdf', out);
})();
