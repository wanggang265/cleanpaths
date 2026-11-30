/**
 * E2E — Wave 1 Outline mode (2026-11-30).
 * Flow: /png-to-dxf/ (only page with the #82 param panel) → upload two-tone
 * PNG → default Cut run (baseline: count LWPOLYLINE in R2000 DXF) → switch
 * seg to Outline (auto rerun) → DXF must contain exactly 1 LWPOLYLINE /
 * 1 LAYER, SVG download exactly 1 <path>. Also 375px viewport overflow check.
 * Run from repo root: node scripts/e2e-outline-mode.cjs
 */
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const EV = path.join(__dirname, '..', 'docs', 'evidence', '2026-11-30-outline-mode');
const BASE = process.env.E2E_BASE || 'http://localhost:3463';

const count = (s, re) => (s.match(re) || []).length;

async function convert(page, file) {
  await page.setInputFiles('input[type=file]', file);
  await page.click('[data-tool-convert]');
  await page.waitForFunction(
    () => document.querySelector('[data-state]')?.dataset.state === 'result',
    { timeout: 180000 },
  );
}

async function downloadDxf(page, out) {
  const [dl] = await Promise.all([
    page.waitForEvent('download'),
    page.click('[data-tool-dl="dxf-r2000"]'),
  ]);
  await dl.saveAs(out);
  return fs.readFileSync(out, 'utf8');
}

(async () => {
  const browser = await chromium.launch();
  const results = {};

  // ---------- desktop flow: cut baseline vs outline ----------
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  page.on('pageerror', (e) => console.log('PAGE-ERROR:', e.message));
  await page.goto(`${BASE}/png-to-dxf/`, { waitUntil: 'networkidle' });
  await convert(page, path.join(EV, 'test-two-tone.png'));

  // default mode must be cut
  results.defaultModeCut = await page.$eval(
    '[data-tool-mode] button[data-mode="cut"]',
    (b) => b.getAttribute('aria-pressed'),
  );

  const cutDxf = await downloadDxf(page, path.join(EV, 'cut-baseline-r2000.dxf'));
  results.cut = {
    lwpolyline: count(cutDxf, /\nLWPOLYLINE\r?\n/g),
    layerEnts: count(cutDxf, /\nLAYER\r?\n/g),
  };

  // switch to Outline → auto rerun
  await page.click('[data-tool-mode] button[data-mode="outline"]');
  await page
    .waitForFunction(() => document.querySelector('[data-state]')?.dataset.state === 'processing', { timeout: 15000 })
    .catch(() => console.log('WARN: processing state not observed (fast rerun?)'));
  await page.waitForFunction(
    () => document.querySelector('[data-state]')?.dataset.state === 'result',
    { timeout: 180000 },
  );

  const panelText = await page.textContent('[data-tool-parampanel]');
  results.outlineHintVisible = panelText.includes('Single outline path');
  results.outlinePressed = await page.$eval(
    '[data-tool-mode] button[data-mode="outline"]',
    (b) => b.getAttribute('aria-pressed'),
  );

  const outDxf = await downloadDxf(page, path.join(EV, 'outline-r2000.dxf'));
  results.outline = {
    lwpolyline: count(outDxf, /\nLWPOLYLINE\r?\n/g),
    layerEnts: count(outDxf, /\nLAYER\r?\n/g),
    closedFlag: /LWPOLYLINE\r?\n(?:.*\r?\n)*?70\r?\n1\r?\n/.test(outDxf),
    layerNames: [...outDxf.matchAll(/\nLAYER\r?\n(?:.*\r?\n)*?2\r?\n([^\r\n]+)\r?\n/g)].map((m) => m[1]),
  };

  const [dlSvg] = await Promise.all([
    page.waitForEvent('download'),
    page.click('[data-tool-dl="svg"]'),
  ]);
  const svgPath = path.join(EV, 'outline-output.svg');
  await dlSvg.saveAs(svgPath);
  const svg = fs.readFileSync(svgPath, 'utf8');
  results.outline.svgPaths = count(svg, /<path[\s>]/g);

  await page.screenshot({ path: path.join(EV, 'desktop-outline-result.png'), fullPage: true });
  await page.close();

  // ---------- 375px mobile: overflow + panel render ----------
  const mob = await browser.newPage({ viewport: { width: 375, height: 812 } });
  await mob.goto(`${BASE}/png-to-dxf/`, { waitUntil: 'networkidle' });
  await convert(mob, path.join(EV, 'test-two-tone.png'));
  await mob.click('[data-tool-mode] button[data-mode="outline"]');
  await mob
    .waitForFunction(() => document.querySelector('[data-state]')?.dataset.state === 'processing', { timeout: 15000 })
    .catch(() => {});
  await mob.waitForFunction(
    () => document.querySelector('[data-state]')?.dataset.state === 'result',
    { timeout: 180000 },
  );
  results.mobile375 = await mob.evaluate(() => ({
    scrollWidth: document.documentElement.scrollWidth,
    clientWidth: document.documentElement.clientWidth,
    innerWidth: window.innerWidth,
    segButtons: document.querySelectorAll('[data-tool-mode] button').length,
  }));
  const segBox = await mob.locator('[data-tool-mode]').boundingBox();
  results.mobile375.segBox = segBox;
  await mob.screenshot({ path: path.join(EV, 'mobile-375-outline-panel.png'), fullPage: true });
  await mob.close();

  await browser.close();
  console.log(JSON.stringify(results, null, 2));
  fs.writeFileSync(path.join(EV, 'e2e-results.json'), JSON.stringify(results, null, 2));
})().catch((e) => {
  console.error('E2E FAILED:', e);
  process.exit(1);
});
