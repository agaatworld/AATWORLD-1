// node render_ad.js <designDir> <outPdf> - renders ad.html, reports overflow and per-module geometry
const { chromium } = require('playwright');
(async () => {
  const [, , dir, out] = process.argv;
  const b = await chromium.launch(); const p = await b.newPage();
  p.on('pageerror', e => console.log('PAGEERROR', e.message)); p.on('requestfailed', r => console.log('REQFAIL', r.url()));
  await p.goto('file://' + dir + '/ad.html', { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
  const rep = await p.evaluate(() => {
    const mm = 96 / 25.4, res = [];
    document.querySelectorAll('.page').forEach((pg, i) => {
      const live = pg.querySelector('.live'), L = live.getBoundingClientRect(), T = pg.querySelector('.trim').getBoundingClientRect();
      let maxB = 0; live.querySelectorAll('*').forEach(e => { const r = e.getBoundingClientRect(); if (r.height) maxB = Math.max(maxB, r.bottom); });
      const over = live.scrollHeight - live.clientHeight;
      res.push(`p${i + 1}: content bottom ${((maxB - T.top) / mm).toFixed(1)}mm (live ends ${((L.bottom - T.top) / mm).toFixed(1)}mm)${over > 1 ? '  OVERFLOW ' + (over / mm).toFixed(1) + 'mm' : ''}`);
      pg.querySelectorAll('.txt').forEach(t => { const r = t.getBoundingClientRect(); const sc = t.scrollHeight - t.clientHeight; if (sc > 1) res.push(`   txt overflow ${(sc / mm).toFixed(1)}mm: ${t.textContent.slice(0, 20)}`); });
      pg.querySelectorAll('.stage').forEach(s => { const r = s.getBoundingClientRect(), im = s.querySelector('.rob').getBoundingClientRect();
        if (im.top < r.top + 2) res.push(`   stage too small for image (${((r.top - im.top) / mm).toFixed(1)}mm): ${s.textContent.trim().slice(0, 20)}`);
        if (im.width > r.width + 1) res.push(`   image wider than stage: ${s.textContent.trim().slice(0, 20)}`); });
    });
    return res;
  });
  rep.forEach(x => console.log(x));
  await p.pdf({ path: out, width: '216mm', height: '303mm', printBackground: true, preferCSSPageSize: true }); await b.close();
})();
