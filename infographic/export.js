// Export infographic.html to high-res PNG (3x) and PDF. Usage: node infographic/export.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = __dirname;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1440 }, deviceScaleFactor: 3 });
  await p.goto('file://' + path.join(dir, 'infographic.html'));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  const h = await p.evaluate(() => document.querySelector('.page').scrollHeight);
  console.log('page height', h); await p.setViewportSize({ width: 1080, height: h });
  await p.screenshot({ path: path.join(dir, 'Jess-Boyd-AI-Tool-Stack-Infographic.png'), clip: { x: 0, y: 0, width: 1080, height: h } });
  await p.pdf({ path: path.join(dir, 'Jess-Boyd-AI-Tool-Stack-Infographic.pdf'), width: '1080px', height: (h + 2) + 'px', printBackground: true, pageRanges: '1' });
  await b.close();
})();
