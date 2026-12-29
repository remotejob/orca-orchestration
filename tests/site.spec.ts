import AxeBuilder from "@axe-core/playwright";
import { expect, test, type Page } from "@playwright/test";
import { pages } from "./pages";

const notFound = [
  { path: "/no-such-page", lang: "ru" },
  { path: "/en/no-such-page", lang: "en" },
];

/** Loads a page and records CSP violations, script errors and requests to other origins. */
async function open(page: Page, path: string, origin: string) {
  const problems: string[] = [];
  page.on("console", (message) => {
    // Chrome logs the 404 status of the page under test as an error.
    if (message.type() === "error" && !message.text().startsWith("Failed to load resource")) {
      problems.push(message.text());
    }
  });
  page.on("pageerror", (error) => problems.push(String(error)));
  page.on("request", (request) => {
    const url = new URL(request.url());
    if (url.protocol !== "data:" && url.origin !== origin) {
      problems.push(`third-party request: ${url.href}`);
    }
  });
  const response = await page.goto(path, { waitUntil: "networkidle" });
  return { response: response!, problems };
}

async function expectNoViolations(page: Page) {
  const { violations } = await new AxeBuilder({ page }).analyze();
  expect(violations.map(({ id, nodes }) => ({ id, targets: nodes.map((n) => n.target) }))).toEqual(
    [],
  );
}

async function expectNoOverflow(page: Page) {
  for (const width of [320, 2560]) {
    await page.setViewportSize({ width, height: 900 });
    const overflow = await page.evaluate(
      () => document.documentElement.scrollWidth - document.documentElement.clientWidth,
    );
    expect(overflow, `horizontal overflow at ${width}px`).toBe(0);
  }
}

/** Every same-site link and resource on the page must exist, including `#fragment` targets. */
async function expectNoBrokenLinks(page: Page, origin: string) {
  const references = await page.evaluate(() =>
    [...document.querySelectorAll("a[href], link[href], img[src], script[src], source[src]")].map(
      (element) => element.getAttribute("href") ?? element.getAttribute("src")!,
    ),
  );
  for (const reference of new Set(references)) {
    // Resolved in the document itself: fetching the current URL of a 404 page would fail.
    if (reference.startsWith("#")) {
      const id = decodeURIComponent(reference.slice(1));
      if (id) await expect(page.locator(`[id="${id}"]`), `missing anchor: ${reference}`).toHaveCount(1);
      continue;
    }
    const url = new URL(reference, page.url());
    // Canonical and hreflang use the configured site URL, so they are not same-origin here.
    if (url.origin !== origin) continue;
    const target = await page.request.get(url.pathname + url.search);
    expect(target.status(), `broken link: ${reference}`).toBe(200);
    if (url.hash.length > 1) {
      const id = decodeURIComponent(url.hash.slice(1));
      expect(await target.text(), `missing anchor: ${reference}`).toContain(`id="${id}"`);
    }
  }
}

function expectSecurityHeaders(headers: Record<string, string>) {
  const csp = headers["content-security-policy"] ?? "";
  expect(csp).toContain("default-src 'none'");
  expect(csp).not.toContain("unsafe-inline");
  expect(headers["x-content-type-options"]).toBe("nosniff");
  expect(headers["referrer-policy"]).toBe("strict-origin-when-cross-origin");
}

test("the build contains pages in both languages", () => {
  expect(pages).toContain("/");
  expect(pages.filter((path) => path.startsWith("/en/"))).not.toEqual([]);
});

for (const path of pages) {
  test(path, async ({ page, baseURL }) => {
    const origin = new URL(baseURL!).origin;
    const { response, problems } = await open(page, path, origin);
    expect(response.status()).toBe(200);
    expectSecurityHeaders(response.headers());
    await expectNoViolations(page);
    await expectNoOverflow(page);
    await expectNoBrokenLinks(page, origin);
    expect(problems).toEqual([]);
  });
}

for (const { path, lang } of notFound) {
  test(`404 for ${path}`, async ({ page, baseURL }) => {
    const origin = new URL(baseURL!).origin;
    const { response, problems } = await open(page, path, origin);
    expect(response.status()).toBe(404);
    expectSecurityHeaders(response.headers());
    await expect(page.locator("html")).toHaveAttribute("lang", lang);
    await expectNoViolations(page);
    await expectNoOverflow(page);
    await expectNoBrokenLinks(page, origin);
    expect(problems).toEqual([]);
  });
}
