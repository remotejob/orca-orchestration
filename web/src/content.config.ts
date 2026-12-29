import { glob } from "astro/loaders";
import { z } from "astro/zod";
import { defineCollection } from "astro:content";

// The approved texts live in docs/content. A missing or unknown field fails the build here;
// a missing translation or a mismatch between languages fails it in lib/content.ts.
const text = z.string().trim().min(1);
const page = {
  lang: z.enum(["ru", "en"]),
  title: text,
  status: z.literal("draft"),
  sources: z.array(text).min(1),
};
const singlePage = { ...page, description: text, page: text, path: text };
const link = z.strictObject({ label: text, note: text, url: z.url() });

const load = (pattern: string) =>
  glob({
    base: "../docs/content",
    pattern: `{ru,en}/${pattern}.md`,
    // Without this the loader uses `slug`, which is the same in both languages.
    generateId: ({ entry }) => entry.replace(/\.md$/, ""),
  });

export const collections = {
  home: defineCollection({
    loader: load("home"),
    schema: z.strictObject({
      ...singlePage,
      demoNote: text,
      name: text,
      role: text,
      lead: text,
      availability: text,
      projectsNote: text,
      experienceNote: text,
      portraitAlt: text,
      cv: link,
      contact: link,
    }),
  }),
  projectList: defineCollection({
    loader: load("projects"),
    schema: z.strictObject({ ...singlePage, heading: text }),
  }),
  about: defineCollection({
    loader: load("about"),
    schema: z.strictObject({
      ...singlePage,
      heading: text,
      jobs: z
        .array(z.strictObject({ years: text, role: text, place: text.optional(), work: text.optional() }))
        .min(1),
      skills: z
        .array(z.strictObject({ group: text, items: z.record(text, z.number().int().positive()) }))
        .min(1),
      languages: text,
    }),
  }),
  contact: defineCollection({
    loader: load("contact"),
    schema: z.strictObject({
      ...singlePage,
      heading: text,
      links: z.array(z.strictObject({ label: text, text, url: z.url() })).min(1),
    }),
  }),
  projects: defineCollection({
    loader: load("projects/*"),
    schema: z.strictObject({
      ...page,
      slug: z.string().regex(/^[a-z0-9-]+$/),
      order: z.number().int().positive(),
      summary: text,
      date: text,
      stack: z.array(text).min(1),
      repo: z.url(),
      diagram: z.strictObject({
        /** Text alternative of the whole diagram. */
        alt: text,
        /** Name and explanation of each stop; the keys match lib/diagrams.ts. */
        labels: z.record(text, z.tuple([text, text])),
      }),
    }),
  }),
};
