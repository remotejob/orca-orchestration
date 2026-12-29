import process from "node:process";
import { defineConfig } from "astro/config";

// Every page is prerendered to web/dist. The edge Worker serves that directory as static assets.
export default defineConfig({
  output: "static",
  // Set SITE_URL for a real deployment. The default is a reserved name that never resolves.
  site: process.env.SITE_URL ?? "https://portfolio.example",
  trailingSlash: "always",
  // "preserve" keeps pages/en/404.astro as en/404.html, which nearest-404 handling needs.
  build: { format: "preserve", inlineStylesheets: "never" },
  // The CSP allows files from this site only, so nothing may become a data: URL.
  vite: { build: { assetsInlineLimit: 0 } },
  devToolbar: { enabled: false },
});
