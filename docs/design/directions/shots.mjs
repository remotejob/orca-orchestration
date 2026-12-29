/* global document, innerWidth */
// Captures full-page screenshots. Usage: PLAYWRIGHT=<path to playwright-core> node shots.mjs [direction ...]
import { createRequire } from "node:module";
import { fileURLToPath, URL } from "node:url";
import console from "node:console";
import process from "node:process";
const { chromium } = createRequire(import.meta.url)(process.env.PLAYWRIGHT);
const here = fileURLToPath(new URL(".", import.meta.url));
const dirs = { "a-chertezh": ["light", "dark"], "b-marshrut": ["light"], "c-zhurnal": ["light", "dark"] };
const only = process.argv.slice(2);
const browser = await chromium.launch({ executablePath: process.env.CHROME ?? "/usr/bin/google-chrome" });
const jobs = [];
for (const [dir, themes] of Object.entries(dirs)) {
  if (only.length && !only.includes(dir)) continue;
  for (const theme of themes) for (const page of ["home", "case", "home-en"]) for (const width of [390, 1280]) {
    if (page === "home-en" && theme === "dark") continue;
    jobs.push({ dir, theme, page, width });
  }
}
await Promise.all(jobs.map(async ({ dir, theme, page, width }) => {
  const p = await browser.newPage({ viewport: { width, height: width === 390 ? 844 : 900 }, colorScheme: theme });
  await p.goto(`file://${here}${dir}/${page}.html`);
  await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => ({
    over: document.documentElement.scrollWidth - innerWidth,
    clip: [...document.querySelectorAll("main *,header *,footer *")].filter((e) => !e.closest("svg") && !e.classList.contains("skip") && e.getClientRects().length && e.getBoundingClientRect().right > innerWidth + 1).slice(0, 3).map((e) => e.tagName + "." + e.className),
    small: [...document.querySelectorAll("a")].filter((e) => { const b = e.getBoundingClientRect(); return b.width && !e.classList.contains("skip") && b.height < 24; }).map((e) => e.textContent.slice(0, 20)),
    fonts: [...document.fonts].filter((f) => f.status !== "loaded").map((f) => f.family),
  }));
  const file = `screenshots/${dir}_${page}_${width}${theme === "dark" ? "_dark" : ""}.png`;
  await p.screenshot({ path: here + file, fullPage: true });
  console.log(file, JSON.stringify(r));
  await p.close();
}));
await browser.close();
