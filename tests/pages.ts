import { readdirSync } from "node:fs";
import { fileURLToPath } from "node:url";

const dist = fileURLToPath(new URL("../web/dist", import.meta.url));

// Every built page is tested, so a new page needs no change here.
export const pages = readdirSync(dist, { recursive: true, encoding: "utf8" })
  .map((file) => file.replaceAll("\\", "/"))
  .filter((file) => file.endsWith(".html") && !/(^|\/)404\.html$/.test(file))
  .map((file) => `/${file}`.replace(/index\.html$/, "").replace(/\.html$/, ""))
  .sort();
