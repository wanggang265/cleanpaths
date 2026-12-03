// One-off: render public/assets/logo.svg into public/apple-touch-icon.png (180x180).
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const logoPath = path.resolve(__dirname, '../public/assets/logo.svg');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 180, height: 180 } });
  // Apple touch icons get rounded by iOS; give the icon full-bleed background
  // matching the logo's rounded-rect fill so corners are not transparent.
  await page.setContent(`<!doctype html><html><body style="margin:0;background:#1E2430;display:flex;align-items:center;justify-content:center;width:180px;height:180px">
    <img src="file://${logoPath}" style="width:180px;height:180px">
  </body></html>`);
  await page.screenshot({
    path: path.resolve(__dirname, '../public/apple-touch-icon.png'),
    clip: { x: 0, y: 0, width: 180, height: 180 },
  });
  await browser.close();
  console.log('apple-touch-icon.png written');
})();
