import type { APIRoute, InferGetStaticPropsType } from "astro";
import { getPage, getProjects } from "../../lib/content";
import { LANGS } from "../../lib/i18n";
import { draw } from "../../lib/social-image";

export async function getStaticPaths() {
  const images = await Promise.all(
    LANGS.map(async (lang) => {
      const { name, role, lead } = (await getPage("home", lang)).data;
      const projects = await getProjects(lang);
      return [
        { params: { image: lang as string }, props: { title: name, subtitle: role, note: lead } },
        ...projects.map(({ data }) => ({
          params: { image: `${lang}/${data.slug}` },
          props: { title: data.title, subtitle: name, note: data.stack.join(", ") },
        })),
      ];
    }),
  );
  return images.flat();
}

type Props = InferGetStaticPropsType<typeof getStaticPaths>;

export const GET: APIRoute<Props> = async ({ props }) =>
  new Response(new Uint8Array(await draw(props)), { headers: { "Content-Type": "image/png" } });
