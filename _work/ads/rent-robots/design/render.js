// node render.js <dir> <scale>  -> PNG previews (and PDFs with --pdf)
const { chromium } = require('playwright');
(async () => {
  const dir = process.argv[2], scale = +(process.argv[3] || 1), pdf = process.argv.includes('--pdf');
  const b = await chromium.launch();
  for (const n of ['page1', 'page2']) {
    const p = await b.newPage({ viewport: { width: 816, height: 1145 }, deviceScaleFactor: scale });
    p.on('pageerror', e => console.log('PAGEERROR', n, e.message));
    p.on('requestfailed', r => console.log('REQFAIL', n, r.url()));
    await p.goto('file://' + dir + '/' + n + '.html', { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const el = await p.$('.page');
    await el.screenshot({ path: `${dir}/out/${n}_preview.png` });
    if (pdf) await p.pdf({ path: `${dir}/out/${n}.pdf`, width: '216mm', height: '303mm', printBackground: true, preferCSSPageSize: true });
    const geo = await p.evaluate(() => { const f=document.querySelector('.flow'), b=document.querySelector('.band'); if(!f) return null; const pr=document.querySelector('.page').getBoundingClientRect(); const mm=v=>((v-pr.top)/96*25.4).toFixed(1); return {flowBottom: mm(f.getBoundingClientRect().bottom), bandTop: mm(b.getBoundingClientRect().top)}; }); if (geo) console.log('GEO', n, JSON.stringify(geo));
    const over = await p.evaluate(() => [...document.querySelectorAll('.card .ds,.card .nm,.svc li,h1,h2,.sub,.cta b,.contact div')].filter(e => e.scrollWidth > e.clientWidth + 1).map(e => e.textContent.slice(0, 30)));
    if (over.length) console.log('OVERFLOW', n, over);
    await p.close();
  }
  await b.close();
})();
