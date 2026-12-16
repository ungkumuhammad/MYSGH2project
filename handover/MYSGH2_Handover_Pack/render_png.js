// Render html/slideNN_*.html to PNG/Slide_NN_*.png at 1920x1080.
// Run: node render_png.js [filter]   (Playwright is preinstalled; browser at /opt/pw-browsers)
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const only = process.argv[2];
(async () => {
  const dir = path.join(__dirname, 'html');
  const out = path.join(__dirname, 'PNG');
  fs.mkdirSync(out, { recursive: true });
  const files = fs.readdirSync(dir).filter(f => f.endsWith('.html')).sort();
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  for (const f of files) {
    if (only && !f.includes(only)) continue;
    await page.goto('file://' + path.join(dir, f));
    await page.waitForTimeout(250);
    // overflow check: content must end above the source strip (y = 972)
    const r = await page.evaluate(() => {
      const els = [...document.querySelectorAll('.content *')];
      const bottom = Math.max(...els.map(e => e.getBoundingClientRect().bottom));
      const right = Math.max(...els.map(e => e.getBoundingClientRect().right));
      const t = document.querySelector('.title');
      return { bottom: Math.round(bottom), right: Math.round(right), titleOver: t.scrollHeight > t.clientHeight + 2 };
    });
    const flag = (r.bottom > 966 || r.right > 1836 || r.titleOver) ? '  <-- CHECK' : '';
    console.log(f, JSON.stringify(r) + flag);
    const m = f.match(/^slide(\d+)_(.*)\.html$/);
    await page.screenshot({ path: path.join(out, `Slide_${m[1]}_${m[2]}.png`) });
  }
  await browser.close();
})();
