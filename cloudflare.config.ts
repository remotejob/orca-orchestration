import { bindings, defineConfig, defineContainer, exports } from "cf/config";
import * as entrypoint from "./worker/src/index.ts" with { type: "cf-worker" };

const api = defineContainer({
  name: "portfolio-api",
  schedulingPolicy: "durable-object",
  images: {
    base: { dockerfile: "./api/Dockerfile", buildContext: "./api" },
  },
});

export default defineConfig({
  worker: {
    name: "portfolio",
    entrypoint,
    compatibilityDate: "2026-12-28",
    // Static files are served without running the Worker; only the API runs it first.
    // An unknown path gets the nearest 404.html, so /en/... gets the English page.
    assets: { runWorkerFirst: ["/api", "/api/*"], notFoundHandling: "404-page" },
    env: { ASSETS: bindings.assets() },
    exports: {
      ApiContainer: exports.durableObject({ storage: "sqlite", container: api }),
    },
  },
  containers: [api],
});
