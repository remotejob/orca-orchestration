# Product

<!-- impeccable:product-schema 1 -->

Confirmed on 2026-12-29 through the Milestone 1 brief agreed with the repository owner. Facts about the
person come from the public CV: <https://mazurov.net/mazurov_cv_ru.pdf> (one page, in Russian).

## Platform

web

## Users

**Primary: HR specialists and recruiters**, mostly not engineers. They have a vacancy to fill, many
candidates to compare and little time for each. Their job on this site is to decide whether to
contact this person and to pass a link on to the hiring manager.

**Secondary: the technical hiring manager** who receives that link and wants proof: architecture,
code, tests, results and limitations.

## Product Purpose

A portfolio of Aleksander Mazurov (Алекс Мазуров), AI and DevOps engineer, looking for work in AI. It turns
a one-page CV and public repositories into something a recruiter can understand and an engineer can
check.

Success: within one minute of opening the home page, a recruiter can find

1. the role and what this person does
2. work experience
3. skills
4. selected projects
5. the CV
6. a way to make contact

A technical reader can get from any project summary to its architecture, results and source code in
one click.

## Positioning

An engineer who builds AI agents and also the infrastructure they run on: ten years of backend and
infrastructure work, the last four years in AI (CV, "О себе"). Every claim can be checked: it links to a
public repository or comes from the CV.

## Demo status

This is a **demo portfolio site** built on a real public CV and real projects. A small note that is
always visible, on every page and in both languages, says so. It is readable text, not a banner that
covers content or must be dismissed.

- Russian: «Демонстрационный сайт. Данные взяты из публичного резюме и публичных репозиториев.»
- English: "Demo site. The information comes from a public CV and public repositories."

The note describes the site, not the projects: the projects and the experience are real.

## Pages

| Page | Russian | English | Must answer |
| --- | --- | --- | --- |
| Home | `/` | `/en/` | Who is this, what do they do, what have they built, how do I get the CV or make contact? |
| Projects | `/projects/` | `/en/projects/` | Which projects are there, and which one is relevant to my vacancy? |
| Case study (five) | `/projects/<slug>/` | `/en/projects/<slug>/` | What was the problem, the approach, the architecture and the result? Where is the code? |
| About | `/about/` | `/en/about/` | Experience, skills with years, languages, location |
| Contact | `/contact/` | `/en/contact/` | How do I reach this person? |

Case studies, all from `gitlab.com/ai-agents-dev` except `gpu-homelab-use`, which is in
`gitlab.com/development-ai`:

- `ai-agents-in-go`
- `gpu-homelab-use`
- `simple-harness-agent`
- `sandbox-sdk-cloudflare`
- `openai-sdk-cloudflare`

There is no publications page in the first version. The AI demos (questions about the work, semantic
search) and the contact form come in later milestones; until they work, the site does not advertise
them.

## Operating Context

- The first visit often starts from a link in a message or a job site, on a phone.
- The recruiter copies facts into their own system, so text is selectable and the CV is a file.
- The link is forwarded, so a case study must make sense without the home page.

## Capabilities and Constraints

- Astro prerendered pages, readable without JavaScript. They do not depend on the API being up.
- Content is Markdown in the repository. There is no CMS.
- The CV exists only as a Russian PDF. English pages link to it and say that it is in Russian.
- Contact details are limited to those in the CV: `mazurov.net/contact`, `gitlab.com/remotejob`,
  `github.com/remotejob`, `huggingface.co/remotejob`. No email address or phone number is published.
- `gpu-homelab-use`: the headline comparison is 175 s against 232 s, with the whole model on the
  graphics card in both cases. Ollama's default settings gave 260 s with 45 of 49 layers on the card;
  quote that number only with those settings.
- The five repositories are public but have no licence file. Call them "public", not "open source".
- Nothing from the repositories that is private by nature is republished: local network addresses,
  tokens, personal data.

Undecided: production domain; how contact messages are delivered (Milestone 3).

## Languages

- Russian is the default and lives at `/`. English lives at `/en/` with the same page structure and the
  same slugs.
- Both versions state the same facts: numbers, dates, names, limitations. If one changes, the other
  changes in the same commit.
- Write each version as natural text, not word for word. Russian is written first.
- The language switch is on every page, leads to the same page in the other language, and names the
  languages «Русский» and "English". Do not redirect by browser language or location.
- The name is «Алекс Мазуров» in Russian and "Aleksander Mazurov" in English. The role is «AI- и
  DevOps-инженер» and "AI and DevOps engineer".
- Product and technology names keep their original spelling (Go, Kubernetes, Cloudflare). In Russian,
  keep an English term where the CV does (fine-tuning, inference), and explain it at first use if a
  recruiter may not know it.
- Russian uses «ёлочки», an em dash with spaces, and a non-breaking space in numbers such as 30 980.
  English uses "quotes" and 30,980.
- Every page declares its language and links to its counterpart (`lang`, `hreflang`).

## Brand Commitments

**Voice:** calm, exact, plain. First person, as in the CV. Short sentences that say what was done and
what came of it.

- Lead with what a thing does for someone, then how it works.
- Explain a technical term the first time, in a few words.
- State limitations as plainly as results.
- No superlatives, no "passionate", no "expert", no hype about AI.

**References:** `bazukin.dev` was named by the owner as a style reference only. Its layout, text and
images are not copied.

**Portrait:** `web/src/assets/portrait.webp`, supplied by the owner on 2026-12-29 for the home page. The
team never generates a photo of a person or takes one from stock.

## Evidence on Hand

- The CV: summary, five employment periods from 1998 on, skills with years, languages, projects.
- Project facts with sources: `docs/content/project-facts.md`.
- Site texts: `docs/content/ru/`, `docs/content/en/`.

Absent, and not to be invented: testimonials, client names, degrees or certificates,
publications, business results, an English CV. A project without measured results says that it has
none.

## Goals

- A recruiter answers the six questions above within a minute, in Russian or English, on a phone.
- Technical depth is always one click away and never in the way.
- Every statement can be traced to the CV or a repository file.

## Anti-goals

- Impressing engineers at the cost of the recruiter's understanding.
- Showing off effects, or making the visitor wait for an animation to read text.
- Skill bars, percentages or star ratings: the CV gives years, so the site gives years.
- Presenting a test assignment, an experiment or a learning project as a commercial product.
- Listing every project. Five are described well; the profiles link to the rest.
- Copying the reference site.

## Product Principles

1. **The recruiter's minute comes first.** Decide order and wording by the six questions.
2. **Plain first, deep second.** Summary in everyday words, then one click to the details.
3. **Proof over claims.** Link to the source, or leave the claim out.
4. **Say what is missing.** An honest gap is better than a filled one.
5. **One set of facts, two languages.** Neither version is second-class.

## Accessibility & Inclusion

WCAG 2.2 AA. Every flow works by keyboard and with a screen reader, layout holds from 320 px, motion
respects `prefers-reduced-motion`, and architecture diagrams have a text alternative in the language
of the page.
