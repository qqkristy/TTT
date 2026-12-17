// Render every SVG under references/svg and lora-dataset/svg to 1024x1024 PNGs.
// Run: node render_png.js   (uses the Playwright + Chromium installed on the machine)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const jobs = [
  [path.join(root, 'references', 'svg'), path.join(root, 'references', 'png')],
  [path.join(root, 'lora-dataset', 'svg'), path.join(root, 'lora-dataset', 'images')],
];

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1024, height: 1024 }, deviceScaleFactor: 1 });
  let count = 0;
  for (const [src, dst] of jobs) {
    fs.mkdirSync(dst, { recursive: true });
    for (const file of fs.readdirSync(src).filter((f) => f.endsWith('.svg')).sort()) {
      const svg = fs.readFileSync(path.join(src, file), 'utf8');
      await page.setContent(`<html><body style="margin:0">${svg}</body></html>`);
      await page.locator('svg').first().screenshot({ path: path.join(dst, file.replace(/\.svg$/, '.png')) });
      count++;
    }
  }
  await browser.close();
  console.log(`rendered ${count} PNGs`);
})();
