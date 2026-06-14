// shot.mjs <plik.html-lub-url> <out.png>
// Renderuje slajd HTML do PNG w 1920x1080 (headless Chromium / Playwright).
// Przyjmuje sciezke lokalna (file://) albo URL http. Assety wzgledne dzialaja przez file://.
import { chromium } from 'playwright';
import path from 'path';

const [, , target, out] = process.argv;
const url = /^https?:/.test(target) ? target : 'file://' + path.resolve(target);

const browser = await chromium.launch({ args: ['--allow-file-access-from-files'] });
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
await page.goto(url, { waitUntil: 'networkidle' });
await page.waitForTimeout(1400); // poczekaj na fonty i obrazy
await page.screenshot({ path: out });
await browser.close();
