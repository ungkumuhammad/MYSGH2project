const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [,, html, outDir, scale] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: Number(scale||2) });
  await p.goto('file://' + path.resolve(html));
  await p.evaluate(() => document.fonts.ready);
  const ids = await p.$$eval('section.slide', els => els.map(e => e.id));
  // overflow check
  const over = await p.$$eval('section.slide', els => els.map(s => {
    const r = s.getBoundingClientRect(); const bad = [];
    s.querySelectorAll('.card,.flag,table').forEach(c => { const q=c.getBoundingClientRect();
      if (q.bottom > r.bottom - 46 + 1 || q.right > r.right + 1) bad.push(c.className + ' ' + Math.round(q.bottom - r.top));
      if (c.scrollHeight > c.clientHeight + 2) bad.push('scroll:'+c.className); });
    return s.id + ': ' + bad.join(' | ');
  }));
  console.log(over.filter(x=>!x.endsWith(': ')).join('\n') || 'no overflow');
  for (const [i,id] of ids.entries()) {
    await (await p.$('#'+id)).screenshot({ path: `${outDir}/slide_${String(i+1).padStart(2,'0')}.png` });
  }
  await b.close();
})();
