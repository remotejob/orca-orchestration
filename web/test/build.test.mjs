// Checks the built site in web/dist, so run it through `npm test`, which builds first.
import assert from "node:assert/strict";
import { readdir, readFile } from "node:fs/promises";
import { test } from "node:test";
import { fileURLToPath, URL } from "node:url";
import sharp from "sharp";

const dist = fileURLToPath(new URL("../dist/", import.meta.url));
const read = (file) => readFile(dist + file, "utf8");
const files = (await readdir(dist, { recursive: true })).filter((f) => f.endsWith(".html"));
const pages = await Promise.all(
  files.map(async (file) => {
    const html = await read(file);
    const path = `/${file.replace(/index\.html$/, "")}`;
    const lang = path.startsWith("/en/") ? "en" : "ru";
    return { file, path, lang, html, error: file.endsWith("404.html") };
  }),
);
const real = pages.filter(({ error }) => !error);
const count = (html, pattern) => (html.match(pattern) ?? []).length;
const twin = (path) => (path.startsWith("/en/") ? path.slice(3) : `/en${path}`);
const site = new URL(/<loc>([^<]+)<\/loc>/.exec(await read("sitemap.xml"))[1]).origin;

test("has every page in both languages", () => {
  const paths = pages.map(({ path }) => path);
  for (const path of ["/", "/projects/", "/about/", "/contact/", "/404.html"]) {
    assert.ok(paths.includes(path), path);
  }
  assert.equal(paths.filter((p) => /^\/projects\/.+/.test(p)).length, 5);
  for (const path of paths) assert.ok(paths.includes(twin(path)), `${path} has no translation`);
});

for (const { file, path, lang, html, error } of pages) {
  test(file, () => {
    assert.match(html, /^<!doctype html>/i);
    assert.match(html, new RegExp(`<html lang="${lang}"`));
    assert.equal(count(html, /<title>[^<]*\S[^<]*<\/title>/g), 1);
    assert.equal(count(html, /<meta name="description" content="[^"]+"/g), 1);
    assert.equal(count(html, /<main[\s>]/g), 1);
    assert.match(html, /<main[\s>][\s\S]*<h1[\s>][\s\S]*<\/main>/);
    assert.equal(count(html, /<h1[\s>]/g), 1);
    assert.match(html, /<meta name="robots" content="noindex"/);
    assert.match(html, /<p id="demo"[^>]*>[^<]+<\/p>/, "demo note");
    assert.ok(html.includes('href="https://mazurov.net/mazurov_cv_ru.pdf"'), "CV link");
    assert.ok(html.includes(lang === "ru" ? ">English</a>" : ">Русский</a>"), "language switch");
    assert.ok(!html.includes("cef-classification-agent"));
    // The CSP allows no inline code. JSON-LD is data, which browsers do not run.
    assert.equal(count(html, /<script(?! type="application\/ld\+json")/g), 0);
    assert.equal(count(html, /<style[\s>]|\sstyle="|\son\w+="/g), 0);
    if (error) return;

    assert.ok(html.includes(`<link rel="canonical" href="${site}${path}">`));
    for (const target of [path, twin(path)]) {
      const code = target.startsWith("/en/") ? "en" : "ru";
      assert.ok(html.includes(`hreflang="${code}" href="${site}${target}"`), `hreflang ${code}`);
    }
    assert.ok(html.includes(`href="${twin(path)}" lang="`), "the switch leads to the same page");
    for (const [, json] of html.matchAll(/<script type="application\/ld\+json">(.*?)<\/script>/g)) {
      assert.equal(JSON.parse(json)["@context"], "https://schema.org");
    }
  });
}

test("every social image exists and is 1200 by 630", async () => {
  const images = new Set(
    real.map(({ html }) => /property="og:image" content="([^"]+)"/.exec(html)[1]),
  );
  assert.equal(images.size, 12);
  for (const image of images) {
    const png = await readFile(dist + new URL(image).pathname.slice(1));
    assert.deepEqual([png.readUInt32BE(16), png.readUInt32BE(20)], [1200, 630], image);
  }
});

test("the sitemap lists exactly the real pages", async () => {
  const listed = [...(await read("sitemap.xml")).matchAll(/<loc>([^<]+)<\/loc>/g)];
  assert.deepEqual(
    listed.map(([, url]) => new URL(url).pathname).sort(),
    real.map(({ path }) => path).sort(),
  );
});

const fontfile = fileURLToPath(new URL("../src/assets/fonts/GolosText.ttf", import.meta.url));
const attribute = (tag, name) => new RegExp(`\\s${name}="([^"]*)"`).exec(tag)?.[1];

/** Width of a text in Golos Text, measured at ten times the size for precision. */
async function textWidth(text, size, weight) {
  const { info } = await sharp({
    text: {
      text: `<span font_weight="${weight}">${text}</span>`,
      font: `Golos Text ${size * 10}`,
      fontfile,
      rgba: true,
    },
  })
    .raw()
    .toBuffer({ resolveWithObject: true });
  return info.width / 10;
}

// An SVG cuts off what lies outside its viewBox, and the page shows no overflow.
for (const { file, html } of real.filter(({ path }) => /\/projects\/.+/.test(path))) {
  test(`the words fit in the diagrams of ${file}`, async () => {
    const drawings = [...html.matchAll(/<svg class="(wide|tall)"[\s\S]*?<\/svg>/g)];
    assert.deepEqual(drawings.map(([, shape]) => shape), ["wide", "tall"]);
    for (const [svg, shape] of drawings) {
      const [, , width, height] = attribute(svg, "viewBox").split(" ").map(Number);
      const groups = [...svg.matchAll(/<g([^>]*)>([\s\S]*?)<\/g>/g)];
      assert.ok(groups.length > 3);
      for (const [, group, content] of groups) {
        const anchor = attribute(group, "text-anchor");
        const texts = [...content.matchAll(/<text([^>]*)>([^<]+)<\/text>/g)];
        assert.equal(texts.length, 2);
        for (const [, tag, words] of texts) {
          const [x, y, size, weight] = ["x", "y", "font-size", "font-weight"].map((name) =>
            Number(attribute(tag, name)),
          );
          const length = await textWidth(words.trim(), size, weight);
          const left = x - { start: 0, middle: length / 2, end: length }[anchor];
          const place = `${shape}, "${words.trim()}"`;
          assert.ok(left >= 0, `${place} starts at ${left}`);
          assert.ok(left + length <= width, `${place} ends at ${left + length} of ${width}`);
          assert.ok(y - size >= 0 && y + size * 0.3 <= height, `${place} is cut off at ${y}`);
        }
      }
    }
  });
}
