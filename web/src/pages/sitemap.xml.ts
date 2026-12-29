import type { APIRoute } from "astro";
import { getProjects } from "../lib/content";
import { href, LANGS } from "../lib/i18n";

export const GET: APIRoute = async ({ site }) => {
  const cases = (await getProjects("ru")).map(({ data }) => `/projects/${data.slug}/`);
  const pages = ["/", "/projects/", ...cases, "/about/", "/contact/"];
  const url = (path: string) => new URL(path, site).href;
  const entries = pages.flatMap((page) => {
    const alternates = LANGS.map(
      (lang) => `<xhtml:link rel="alternate" hreflang="${lang}" href="${url(href(lang, page))}"/>`,
    ).join("");
    return LANGS.map((lang) => `<url><loc>${url(href(lang, page))}</loc>${alternates}</url>`);
  });
  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
${entries.join("\n")}
</urlset>
`;
  return new Response(xml, { headers: { "Content-Type": "application/xml" } });
};
