# AI Engineer portfolio

An Astro site, a TypeScript edge Worker and a Go API in Cloudflare Containers. The specification
is [issue #1](https://github.com/remotejob/orca-orchestration/issues/1).

The goal is a portfolio that shows projects and publications and offers live AI demos.

```text
browser ── static files ──> Workers Static Assets (web/, prerendered)
        └─ /api/* ──> Worker ──> Durable Object ──> Go container :8080
                        ^                              |
                        └──── http://bindings.internal ┘
```

Static pages never depend on the container. The container has no public internet access and reaches
Cloudflare only through the Worker.

## Status

| Milestone | Scope | State |
| --- | --- | --- |
| 0 Foundation | Astro, Worker and Go container running together | Built and deployed |
| 1 Design and content | Texts in two languages, choice of the visual direction | Done |
| 2 The site | Home, projects, five case studies, about and contact, in Russian and English | Built and deployed |
| 3 Contact | Contact form, spam protection, analytics | Not started |
| 4 AI demos | Questions about the work, semantic search | Not started |
| 5 Launch | Domain, monitoring, search indexing | Not started |

The API has one sample endpoint, `/api/v1/hello`. The site does not use it yet. The deployed version is
kept out of search indexes. Deployment checks are in [the spike notes](docs/spike-m0.md#deployment).

## Requirements

- [nvm](https://github.com/nvm-sh/nvm), for Node 22.23.4 (the version in `.nvmrc`)
- Docker with buildx, running, and usable without `sudo` (tested with 28.1.1 and buildx 0.23.0)
- Go 1.26 or later, only to work on `api/` outside Docker (the image build brings its own Go)

You do not need a Cloudflare account or `cf auth login`. Do not install `cf` globally: the project
pins its own version.

## Run locally

```bash
nvm install   # reads .nvmrc
nvm use
npm ci
npm run dev   # builds the site, then runs cf dev
```

The first start builds the container image, which takes longer. When the server is ready:

- site: <http://localhost:5173/> (Russian) and <http://localhost:5173/en/> (English)
- API: `curl http://localhost:5173/api/v1/hello` returns
  `{"message":"hello from go","gateway":{"value":"gateway-ok"}}`

Restart `npm run dev` after changing anything in `web/`, `docs/content/` or `api/`. Stop it with Ctrl+C.

## Content and site settings

- Page texts are in `docs/content/{ru,en}/`. A missing or unknown field, or a missing translation,
  fails the build. The schema is `web/src/content.config.ts`.
- `SITE_URL` sets the address used in canonical links, the sitemap and social images. The default,
  `https://portfolio.example`, is a placeholder.
- Pages are `noindex` until launch; `INDEXABLE` in `web/src/config.ts` is the switch.
- Security headers are in `web/public/_headers`. The CSP allows files from this site only, with no
  inline scripts or styles.
- [DESIGN.md](DESIGN.md) describes the design system.

## Deploying

Deployment is manual; CI only does a dry run. **`cf deploy` without `--dry-run` changes a real
Cloudflare account and can cost money.** It needs `cf auth login`, Docker, and an account with
Containers enabled.

```bash
SITE_URL=https://<your-address> npm run build    # sets canonical links, sitemap, social images
npx --no-install cf deploy --prebuilt --dry-run  # validates only
npx --no-install cf deploy --prebuilt            # uploads
```

Without `SITE_URL` the pages point to the placeholder address. Afterwards check a page, an unknown path
(404) and `/api/v1/hello`; the first API request is slower because the container starts.

## Checks

```bash
npm run lint
npm run typecheck
npm test
npm run build                                    # Astro build and cf build
npx --no-install cf deploy --prebuilt --dry-run  # validates only, uploads nothing
```

Browser tests (axe, overflow at 320 and 2560 px, broken links, security headers, 404 pages) run
against the built site without containers. Every page in `web/dist` is tested automatically.

```bash
npx --no-install playwright install chromium     # once
npm run test:browser
```

```bash
cd api
go vet ./...
go run github.com/golangci/golangci-lint/v2/cmd/golangci-lint@v2.16.0 run ./...
go test -race ./...
```

Do not use `npm run <script> --workspaces` at the root: the root is itself listed as a workspace,
so the command calls itself forever. See [the spike notes](docs/spike-m0.md) for the reason.

## Layout

| Path | Contents |
| --- | --- |
| `web/` | Astro site |
| `tests/` | Browser tests of the built site |
| `worker/` | Edge Worker, container Durable Object, bindings gateway |
| `api/` | Go service, Dockerfile, OpenAPI description |
| `cloudflare.config.ts` | Worker and container configuration |
| `vite.config.ts` | Dev server and Worker bundling |
| `docs/content/` | Site texts in both languages and [their sources](docs/content/project-facts.md) |
| `docs/design/` | [The three visual directions](docs/design/directions/README.md) and the choice made |
| `docs/spike-m0.md` | Architecture evidence, deployment checks, limitations and workarounds |
| `PRODUCT.md`, `DESIGN.md` | Audience, voice and language rules; the design system |
| [`ARCHITECTURE.md`](ARCHITECTURE.md) | How the system is built today, and what is not built yet |
| [`CHANGELOG.md`](CHANGELOG.md), [`WORK_JOURNAL.md`](WORK_JOURNAL.md) | What changed; why, what was learned and what is open |

## Troubleshooting

- `EMFILE: too many open files, watch ...`: the host has no free inotify instances. The server
  still works.
- Port 5173 is taken: the server picks another port and prints it.
- API answers 503: the container did not start. Check that Docker is running and read the
  `npm run dev` output.

Under `cf dev` the container cannot reach public hosts, but it can reach services on your Docker
host. See [the spike notes](docs/spike-m0.md).

## License

[MIT](LICENSE). The fonts are under the SIL Open Font License 1.1; its text is next to the font files.
