import { cloudflare } from "@cloudflare/vite-plugin";
import { defineConfig } from "vite";

// Astro builds the site into web/dist. Vite only bundles the Worker and copies
// that directory into the static assets.
export default defineConfig({
  publicDir: "web/dist",
  plugins: [
    cloudflare({
      // Without this `cf dev` ignores web/public/_headers.
      experimental: { headersAndRedirectsDevModeSupport: true },
      // The browser tests set this: the static pages must work with no container at all.
      containers: process.env.SITE_WITHOUT_CONTAINERS !== "1",
    }),
  ],
  server: {
    // The Vite root is the repository root; watch only what `cf dev` serves.
    watch: { ignored: ["**/.agents/**", "**/.claude/**", "**/.gemini/**", "**/api/**"] },
    // Without this the dev server also serves every file under the repository root.
    fs: { allow: ["web/dist"], deny: ["**/.*", "**/.*/**"] },
  },
});
