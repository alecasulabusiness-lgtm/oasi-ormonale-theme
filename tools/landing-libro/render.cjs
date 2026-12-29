// Esporta il libro aperto in PNG con fondo trasparente. Uso: node render.cjs [cartella di uscita]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1500, height: 1100 } });
  await p.goto('file://' + path.join(__dirname, 'libro.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(200);
  await p.screenshot({ path: path.join(process.argv[2] || __dirname, 'libro-aperto.png'), omitBackground: true });
  await b.close();
})();
