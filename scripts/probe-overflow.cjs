// 375px overflow probe — cdp-mobile-overflow-detection protocol (elements crossing viewport edge).
const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 375, height: 812 } });
  await page.goto('http://localhost:3463/png-to-dxf/', { waitUntil: 'networkidle' });
  await page.setInputFiles('input[type=file]', 'docs/evidence/2026-11-30-outline-mode/test-two-tone.png');
  await page.click('[data-tool-convert]');
  await page.waitForFunction(() => document.querySelector('[data-state]')?.dataset.state === 'result', { timeout: 180000 });
  await page.click('[data-tool-mode] button[data-mode="outline"]');
  await page.waitForFunction(() => document.querySelector('[data-state]')?.dataset.state === 'result', { timeout: 180000 });
  const r = await page.evaluate(() => {
    const vw = document.documentElement.clientWidth;
    const bad = [];
    document.querySelectorAll('body *').forEach((el) => {
      const rect = el.getBoundingClientRect();
      if (rect.width && (rect.right > vw + 1 || rect.left < -1)) {
        bad.push({ tag: el.tagName, cls: (el.className || '').toString().slice(0, 60), left: Math.round(rect.left), right: Math.round(rect.right) });
      }
    });
    return { vw, scrollW: document.documentElement.scrollWidth, offenders: bad.slice(0, 10) };
  });
  console.log(JSON.stringify(r, null, 2));
  await browser.close();
})();
