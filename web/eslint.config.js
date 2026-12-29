import astro from "eslint-plugin-astro";
import { defineConfig, globalIgnores } from "eslint/config";
import root from "../eslint.config.js";

export default defineConfig(
  globalIgnores(["dist/", ".astro/"]),
  root,
  astro.configs.recommended,
);
