// Genera los PDF de AMMA a partir de los HTML en editorial/src.
// Uso: node editorial/build.js 01-guia-principal
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const names = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const name of names) {
    const src = path.resolve(__dirname, 'src', `${name}.html`);
    await page.goto('file://' + src, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    const out = path.resolve(__dirname, 'pdf', `${name}.pdf`);
    await page.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
    console.log('ok', out);
  }
  await browser.close();
})();
