import { join } from "node:path";
import process from "node:process";
import sharp from "sharp";

// The TTF is for the build only: sharp cannot read WOFF2. Visitors never download it.
const fontfile = join(process.cwd(), "src/assets/fonts/GolosText.ttf");
const left = 190;

const background = `<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630">
  <rect width="1200" height="630" fill="#0b4a3b"/>
  <path d="M90 150V630" stroke="#ffcb2e" stroke-width="18"/>
  <circle cx="90" cy="150" r="40" fill="#0b4a3b" stroke="#ffcb2e" stroke-width="10"/>
  <circle cx="90" cy="150" r="27" fill="#fff" stroke="#0b4a3b" stroke-width="12"/>
</svg>`;

const escape = (text: string) =>
  text.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;");

const line = (text: string, size: number, weight: number, colour: string) =>
  sharp({
    text: {
      text: `<span foreground="${colour}" font_weight="${weight}">${escape(text)}</span>`,
      font: `Golos Text ${size}`,
      fontfile,
      width: 920,
      rgba: true,
    },
  })
    .png()
    .toBuffer({ resolveWithObject: true });

/** A 1200×630 sign in the style of the site. */
export async function draw(words: { title: string; subtitle: string; note: string }) {
  const parts = await Promise.all([
    line(words.title, words.title.length > 20 ? 72 : 100, 800, "#ffffff"),
    line(words.subtitle, 44, 700, "#ffcb2e"),
    line(words.note, 32, 400, "#cfe6dc"),
  ]);
  let top = 105;
  const layers = parts.map(({ data, info }) => {
    const layer = { input: data, left, top };
    top += info.height + 36;
    return layer;
  });
  if (top - 36 > 600) throw new Error(`The social image for "${words.title}" is too tall`);
  return sharp(Buffer.from(background)).composite(layers).png({ palette: true }).toBuffer();
}
