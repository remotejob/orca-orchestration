import { defineConfig, devices } from "@playwright/test";

const port = 4173;

// Tests the built site (`npm run build`) in workerd, including `_headers` and 404 handling.
export default defineConfig({
  testDir: "tests",
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  reporter: "list",
  use: { ...devices["Desktop Chrome"], baseURL: `http://localhost:${port}` },
  webServer: {
    command: `npx --no-install vite preview --port ${port} --strictPort`,
    url: `http://localhost:${port}/`,
    env: { SITE_WITHOUT_CONTAINERS: "1", CF_SEND_TELEMETRY: "false" },
    reuseExistingServer: false,
  },
});
