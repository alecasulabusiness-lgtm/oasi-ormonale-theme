// Esporta i due mockup del libro in PNG con fondo trasparente. Uso: node render.cjs [cartella di uscita]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const out = process.argv[2] || __dirname;
  const b = await chromium.launch();
  for (const [vista, w, h] of [['chiuso', 1000, 1240], ['aperto', 1500, 1100]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + path.join(__dirname, 'libro.html') + '?vista=' + vista);
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(200);
    await p.screenshot({ path: path.join(out, 'libro-' + vista + '.png'), omitBackground: true });
  }
  await b.close();
})();
