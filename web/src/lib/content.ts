import { getCollection, getEntry, type CollectionEntry } from "astro:content";
import { href, LANGS, other, ui, type Lang } from "./i18n";

export type Project = CollectionEntry<"projects">;
type PageName = "home" | "projectList" | "about" | "contact";

export interface Section {
  heading: string;
  html: string;
}

/** A page that exists once per language. Fails the build when a translation is missing. */
export async function getPage<Name extends PageName>(name: Name, lang: Lang) {
  const file = name === "projectList" ? "projects" : name;
  const entry = await getEntry(name, `${lang}/${file}`);
  if (!entry) throw new Error(`docs/content/${lang}/${file}.md is missing`);
  return entry as CollectionEntry<Name>;
}

/** Splits rendered Markdown into the text before the first h2 and one section per h2. */
export function split(html: string | undefined): { intro: string; sections: Section[] } {
  const parts = (html ?? "").trim().split(/(?=<h2[\s>])/);
  const intro = parts[0]?.startsWith("<h2") ? "" : (parts.shift() ?? "");
  const sections = parts.map((part) => {
    const match = /^<h2[^>]*>([\s\S]*?)<\/h2>([\s\S]*)$/.exec(part);
    if (!match) throw new Error(`Cannot read the section heading in: ${part.slice(0, 80)}`);
    return { heading: match[1]!, html: match[2]!.trim() };
  });
  return { intro: intro.trim(), sections };
}

/** What must be the same in both languages of a case study. */
const shared = ({ data }: Project) =>
  JSON.stringify([data.order, data.stack, data.repo, Object.keys(data.diagram.labels)]);

/** Case studies in site order, checked against the other language and the required sections. */
export async function getProjects(lang: Lang): Promise<Project[]> {
  const all = await getCollection("projects");
  for (const entry of all) {
    const { lang: own, slug } = entry.data;
    if (entry.id !== `${own}/projects/${slug}`) {
      throw new Error(`${entry.id}: lang or slug does not match the file name`);
    }
    const twin = all.find(({ id }) => id === `${other(own)}/projects/${slug}`);
    if (!twin) throw new Error(`${entry.id}: the ${other(own)} translation is missing`);
    if (shared(entry) !== shared(twin)) {
      throw new Error(`${slug}: order, stack, repo or diagram labels differ between languages`);
    }
    const { intro, sections } = split(entry.rendered?.html);
    const headings = sections.map(({ heading }) => heading).join(", ");
    const expected = ui[own].sections.join(", ");
    if (intro || headings !== expected || sections.some(({ html }) => !html)) {
      throw new Error(`${entry.id}: expected non-empty sections ${expected}; found ${headings}`);
    }
  }
  if (all.length === 0) throw new Error(`No case studies found for ${LANGS.join(", ")}`);
  return all.filter((p) => p.data.lang === lang).sort((a, b) => a.data.order - b.data.order);
}

/** schema.org description of the site owner, from the home and contact pages. */
export async function getPerson(lang: Lang, site: URL | undefined) {
  const { name, role, cv, contact } = (await getPage("home", lang)).data;
  const { links } = (await getPage("contact", lang)).data;
  const profiles = links.map(({ url }) => url).filter((url) => url !== cv.url && url !== contact.url);
  return {
    "@type": "Person",
    name,
    jobTitle: role,
    url: new URL(href(lang, "/"), site).href,
    sameAs: profiles,
  };
}
