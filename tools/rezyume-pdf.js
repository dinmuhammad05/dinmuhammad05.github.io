// Rezyume PDF'larini yaratadi: har bir til uchun /rezyume/ sahifasini A4 PDF qilib chop etadi
// (style.css dagi "@media print" qoidalari bilan) va assets/rezyume/ ga yozadi.
//
//   python3 build.py && node tools/rezyume-pdf.js
//
// Talab: Node.js va Playwright (npm i playwright && npx playwright install chromium).
// Sahifalar haqiqiy domen nomi bilan, lekin shu papkadagi fayllardan ochiladi — shunda
// PDF ichidagi havolalar https://dinmuhammad.uz/... bo'lib chiqadi, localhost emas.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const ROOT = path.join(__dirname, '..');
const SITE = 'https://dinmuhammad.uz';
const LANGS = { uz: ['', 'UZ'], ru: ['/ru', 'RU'], en: ['/en', 'EN'], tg: ['/tg', 'TJ'] };
const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript',
  '.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.svg': 'image/svg+xml' };

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.route('**/*', (route) => {
    const url = new URL(route.request().url());
    if (url.origin !== SITE) return route.abort();
    let rel = decodeURIComponent(url.pathname);
    if (rel.endsWith('/')) rel += 'index.html';
    const file = path.join(ROOT, rel);
    if (!file.startsWith(ROOT) || !fs.existsSync(file)) return route.fulfill({ status: 404, body: '' });
    route.fulfill({ body: fs.readFileSync(file), contentType: TYPES[path.extname(file)] || 'application/octet-stream' });
  });
  fs.mkdirSync(path.join(ROOT, 'assets/rezyume'), { recursive: true });
  for (const [lang, [prefix, short]] of Object.entries(LANGS)) {
    await page.goto(`${SITE}${prefix}/rezyume/`);
    const out = `assets/rezyume/Dinmuhammad_Qosimov_Resume_${short}.pdf`;
    await page.pdf({ path: path.join(ROOT, out), format: 'A4', printBackground: true, preferCSSPageSize: true });
    console.log(lang, '->', out);
  }
  await browser.close();
})();
