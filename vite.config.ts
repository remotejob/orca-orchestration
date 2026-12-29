import { cloudflare } from "@cloudflare/vite-plugin";
import { defineConfig } from "vite";

// Astro builds the site into web/dist. Vite only bundles the Worker and copies
// that directory into the static assets.
export default defineConfig({
  publicDir: "web/dist",
  plugins: [cloudflare()],
  server: {
    // The Vite root is the repository root; watch only what `cf dev` serves.
    watch: { ignored: ["**/.agents/**", "**/.claude/**", "**/.gemini/**", "**/api/**"] },
    // Without this the dev server also serves every file under the repository root.
    fs: { allow: ["web/dist"], deny: ["**/.*", "**/.*/**"] },
  },
});
