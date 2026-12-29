# Architecture

How the system is built today, as of 2026-12-29. The target design, including parts that do not exist yet, is
in [issue #1](https://github.com/remotejob/orca-orchestration/issues/1). Measurements and workarounds are in
[the spike notes](docs/spike-m0.md).

## Overview

```mermaid
flowchart LR
    V[Browser] -->|pages, fonts, images| A[Workers Static Assets<br/>web/dist]
    V -->|/api, /api/*| W[Edge Worker<br/>worker/src/index.ts]
    W --> DO[Durable Object<br/>ApiContainer]
    DO -->|HTTP :8080| G[Go API container<br/>api/]
    G -->|http://bindings.internal| B[BindingsGateway<br/>WorkerEntrypoint]
```

Two paths that do not depend on each other:

- **Static site.** Astro prerenders every page. Cloudflare serves the files without running the Worker.
- **API.** The Worker passes `/api/*` to a Go container through a Durable Object. The site does not call the
  API yet; its one public endpoint, `/api/v1/hello`, proves that the whole chain works.

## Components

| Component | Code | Responsibility |
| --- | --- | --- |
| Site | `web/` | Pages in Russian (`/`) and English (`/en/`), sitemap, social images, security headers |
| Site texts | `docs/content/{ru,en}/` | Markdown with front matter, the only source of page content |
| Router | `worker/src/router.ts` | Separates API from assets, issues the request ID, answers 503 when the API fails |
| Container host | `worker/src/container.ts` | Starts the container, waits until it is ready, forwards requests |
| Bindings gateway | `worker/src/gateway.ts`, `probe.ts` | Answers the container's calls to `bindings.internal` |
| API | `api/internal/httpapi/` | Routes, request logging, panic recovery, error format |
| Gateway client | `api/internal/edge/` | The Go side of `bindings.internal` |
| API description | `api/openapi.yaml` | OpenAPI 3.1 |
| Configuration | `cloudflare.config.ts`, `vite.config.ts` | Worker, assets, Durable Object and container; bundling and dev server |

## An API request

1. `runWorkerFirst` sends `/api` and `/api/*` to the Worker. Everything else goes to static assets.
2. The Worker replaces any incoming `X-Request-Id` with a new UUID, so a client cannot choose the ID in the logs.
3. The request goes to the Durable Object named `api`. There is one, so all API traffic shares one container.
4. The Durable Object registers the `bindings.internal` intercept, starts the container if needed and polls
   `/healthz`. Concurrent requests share one check. It currently runs before every request.
5. The request is forwarded to port 8080. For `/api/v1/hello`, Go calls `http://bindings.internal/v1/probe`,
   which the gateway answers.

| Limit | Value |
| --- | --- |
| Container readiness | 15 s in total, 1 s per attempt, 100 ms between attempts |
| Container inactivity timeout | 10 min |
| Call from Go to the gateway | 5 s |
| Go server | 5 s headers, 10 s read, 30 s write, 60 s idle |
| Graceful shutdown on SIGTERM | 10 s |

### Failures

Errors use `application/problem+json` and carry the request ID.

| Situation | Response |
| --- | --- |
| Container does not start or become ready | 503 from the Worker with `Retry-After: 5`; an unready container is destroyed, so the next request starts afresh |
| Gateway call fails | 502 from Go |
| Unknown API path, wrong method | 404, 405 from Go |
| Panic in a handler | 500 from Go, if the response has not started |
| API down | Static pages are unaffected |

## The site build

```text
docs/content/*.md ──> Astro (schemas, translations checked) ──> web/dist ──> Vite / cf build ──> assets + Worker
api/ ──────────────> Docker image (linux/amd64) ─────────────────────────────────────────────> container
```

- **Content is validated at build time.** `web/src/content.config.ts` rejects missing and unknown fields.
  `web/src/lib/content.ts` rejects a missing translation, a case study whose shared facts differ between
  languages, and wrong section headings.
- **Languages** share one set of routes under `web/src/pages/[...lang]/`, with the same slugs.
- **Diagrams** take their geometry from `web/src/lib/diagrams.ts` and their words from the content files. Each
  has a wide and a tall drawing.
- **Social images** are drawn with `sharp` during the build.
- **No JavaScript is shipped** to the browser.
- **Unknown paths** get the nearest `404.html`, so `/en/...` gets the English page.

## Security boundaries

- The container starts with `enableInternet: false`. Its intended way out is `bindings.internal`, and no
  Cloudflare credentials go into it. Under `cf dev` it **can** still reach services on the Docker host, so local
  development is not a sandbox.
- The image is distroless, has no shell and runs as user 65532. Base images are pinned by digest.
- `web/public/_headers` sets a CSP that allows only the site's own files, plus `nosniff` and a referrer policy.
  It covers static files; the Worker adds no such headers to API responses.
- Go logs method, path, status, duration and request ID, never query strings, headers or bodies.
- The dev server may serve only `web/dist`, not the rest of the repository.

## Decisions

| Decision | Reason | Cost |
| --- | --- | --- |
| Static pages never depend on the container | The portfolio must open even when the API is down | API content cannot be part of the first render |
| Go reaches Cloudflare through a gateway in the Worker | Go has no access to Workers bindings, and no API token has to enter the container | One more hop and an internal HTTP contract to maintain |
| One Durable Object, one container | Simple, enough for the current load | No horizontal scaling; heavy load is untested |
| Content as Markdown in the repository | Versioned with the code, no CMS | A text change needs a build and a deployment |
| Strict CSP, no inline code | Small attack surface | Inline styles and scripts cannot be used |
| `"."` listed as an npm workspace | `cf build` fails at the root without it | `npm run <script> --workspaces` recurses forever |

## Checks and deployment

- `.github/workflows/ci.yml` runs on pull requests: lint, type checks, unit and build tests, browser tests, a
  dry-run deployment, Go checks, and an image check (non-root, under 30 MB).
- Deployment is manual; see [the README](README.md#deploying). There is one environment.
- `SITE_URL` sets the public address at build time. `INDEXABLE` in `web/src/config.ts` keeps pages out of search
  indexes until launch.

## Not built yet

Planned in issue #1:

- Contact form with Turnstile, analytics, D1 storage (Milestone 3)
- Rate limits on the API, and HSTS
- Replacing a running container when a new image is deployed: the code does not detect a new image, and the
  rollout has not been tested
- Semantic search and "Ask my work" with Vectorize and Workers AI, with a daily budget (Milestone 4)
- Staging, automatic deployment from `main`, production domain, monitoring (Milestone 5)
