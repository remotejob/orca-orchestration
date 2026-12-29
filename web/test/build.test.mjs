// Checks the built HTML, so run it through `npm test`, which builds first.
import { URL } from "node:url";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { test } from "node:test";

const html = await readFile(new URL("../dist/index.html", import.meta.url), "utf8");
const count = (pattern) => (html.match(pattern) ?? []).length;

test("declares the document type and language", () => {
  assert.match(html, /^<!doctype html>/i);
  assert.match(html, /<html[^>]*\slang="en"/);
});

test("has one non-empty title", () => {
  assert.equal(count(/<title>[^<]*\S[^<]*<\/title>/g), 1);
});

test("has one main landmark containing the only h1", () => {
  assert.equal(count(/<main[\s>]/g), 1);
  assert.equal(count(/<h1[\s>]/g), 1);
  assert.match(html, /<main[\s>][\s\S]*<h1[\s>][\s\S]*<\/main>/);
});

test("is marked as a placeholder and kept out of search indexes", () => {
  assert.match(html, /<main[\s>][\s\S]*This page is a placeholder\.[\s\S]*<\/main>/);
  assert.match(html, /<meta name="robots" content="noindex"/);
});

test("ships no JavaScript or styling", () => {
  assert.equal(count(/<script[\s>]/g), 0);
  assert.equal(count(/<style[\s>]|rel="stylesheet"|\sstyle="/g), 0);
});
