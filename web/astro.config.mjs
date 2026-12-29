import { defineConfig } from "astro/config";

// Every page is prerendered to web/dist. The edge Worker serves that directory as static assets.
export default defineConfig({
  output: "static",
});
