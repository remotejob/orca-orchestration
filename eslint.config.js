import js from "@eslint/js";
import { defineConfig, globalIgnores } from "eslint/config";
import globals from "globals";
import tseslint from "typescript-eslint";

export default defineConfig(
  globalIgnores([
    "**/dist/",
    "**/.astro/",
    ".cloudflare/",
    ".agents/",
    ".claude/",
    ".gemini/",
    "api/",
    "test-results/",
    "playwright-report/",
  ]),
  js.configs.recommended,
  tseslint.configs.recommended,
  { files: ["*.js"], languageOptions: { globals: globals.node } },
);
