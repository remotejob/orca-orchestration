# Milestone 0 spike: Worker, container and Astro under `cf dev`

Date: 2026-12-29. Host: Linux, Docker 28.1.1, buildx 0.23.0.

## Verdict

The architecture of issue #1 works in local simulation: a prerendered page from static assets,
`/api/*` through Worker, Durable Object and Go container, and a Go call back into the Worker
through an outbound intercept. The evidence below is local unless it says otherwise; the later
deployment is recorded under "Deployment".

## Versions

| Tool | Version |
| --- | --- |
| Node / npm | 22.23.4 / 10.9.9 |
| cf | 1.4.0 |
| @cloudflare/vite-plugin / vite | 2.2.3 / 8.4.6 |
| astro | 7.5.4 |
| typescript / eslint / typescript-eslint | 6.0.3 / 10.17.0 / 8.79.0 |
| vitest | 5.1.2 |
| Go (host / CI / image build) | 1.26.6 / 1.26.12 / 1.26.12 |
| golangci-lint | 2.16.0 |

Compatibility date: 2026-12-28. Image: `linux/amd64`, user 65532, 9.12 MB.

## How it fits together

- `npm run dev` builds Astro into `web/dist`, then `cf dev` delegates to Vite with the
  Cloudflare plugin. Vite bundles the Worker and uses `web/dist` as `publicDir`.
- `assets.runWorkerFirst: ["/api", "/api/*"]`: other paths are served from assets.
- `ApiContainer` registers the `bindings.internal` intercept, starts the image with
  `instance: "lite"` and `enableInternet: false`, and forwards only after `/healthz` succeeds
  (15 s limit). A container that never becomes ready is destroyed.

## Evidence

All `cf` commands ran with an empty `HOME` and a cleared environment
(`env -i HOME=<empty dir> PATH=... npm run dev`), so no Cloudflare credentials were available.

| Check | Result |
| --- | --- |
| `GET /` | 200, the placeholder page |
| `GET /api/v1/hello` | 200 `{"message":"hello from go","gateway":{"value":"gateway-ok"}}` |
| First API request (cold) / warm | 0.59 s / 0.05 s |
| First request after `docker stop <container>` | 200 in 0.28-0.32 s (3 runs) |
| `GET /` while stopped | 200, and no container was started |
| `GET /api`, `/api/v1/nope` | 404 problem+json from Go |
| `POST /api/v1/hello` | 405 problem+json from Go |
| Container never listens on 8080 (`ENV ADDR=:9999`) | `/` 200; API 503 problem+json after 15.7 s |
| Container exits at start (`ENTRYPOINT` that fails) | `/` 200; API 503 problem+json after 1.1 s |
| `cf build` | `Build complete` |
| `cf deploy --prebuilt --dry-run` | exit 0, `--dry-run: exiting now.` |

The two failure cases used a temporary copy of the repository with an edited `api/Dockerfile`.
Cold-start figures are from one development machine and say nothing about production.

### Outbound traffic

Checked with `docker exec <container> /server probe <url>`.

| Target | Result |
| --- | --- |
| `https://example.com`, `http://example.com` | blocked (name does not resolve) |
| `1.1.1.1` on 80, 81, 443, 8443; `93.184.215.14`; `169.254.169.254` | blocked (EOF) |
| Host LAN address, port 8080 | blocked (EOF) |
| `http://bindings.internal/v1/probe` | 200 `{"value":"gateway-ok"}` |
| `http://172.17.0.1:8080`, `http://host.docker.internal:8080` | **reachable** |

## Deployment

Deployed by hand on 2026-12-29, with the owner's approval: Milestone 0 (commit 3a42c99), then Milestone 2,
which has since been redeployed from `main`, first from commit 6f3a436.

| Check on the deployed version | Milestone 0 | Milestone 2 |
| --- | --- | --- |
| Static pages | 200 | 200 (home, projects, a case study, about, contact) |
| API through the gateway | 200 | 200 |
| First API request | 5.4 s, including container start | 1.1 s |
| Later API requests | 0.07-0.12 s | 0.10-0.13 s |
| Unknown paths | 404 | 404 in both languages |
| Security headers, canonical link, `noindex` | not checked | present |

The Milestone 2 figures are from one short check after the deployment. It was not recorded whether the
container was cold.

After the deployment of 6f3a436 every live file matched the build. In the first minutes some requests still got
the previous version, and a new page could load without its stylesheet, so wait before checking.

## Limitations

- **The container can reach services on the Docker host** through the bridge gateway, despite
  `enableInternet: false`. Public hosts are blocked. Do not treat local development as a sandbox.
- `lite` limits are not enforced locally (`docker inspect` shows no memory or CPU limit).
- Changes in `web/` or `api/` need a restart of `npm run dev`.
- On a host that has used up its inotify instances (`fs.inotify.max_user_instances`, here 128),
  Vite logs `EMFILE ... watch` errors. Requests are still served.
- The dev server listens on `localhost` (IPv6 `::1` here), port 5173.
- Concurrency: in review, 30 parallel requests were sent locally and all returned 200. Nothing
  heavier was tried.
- Not tested: rollout of a new image to a running container, HTTPS interception.

## Deviations and workarounds

- **`"."` is listed in `workspaces`.** Without it, `cf build` at the repository root fails:
  "The Cloudflare application detection logic has been run in the root of a workspace instead of
  targeting a specific project." The alternative is moving `cloudflare.config.ts` out of the
  root, against the layout in issue #1. Consequences: `node_modules/portfolio` is a link to the
  repository, and `npm run <script> --workspaces` recurses forever, so root scripts name each
  workspace with `--workspace`.
- **`vite.config.ts` and `tsconfig.node.json`** are additions to the layout in issue #1.
- **`server.fs` in `vite.config.ts`.** By default the dev server served repository files such as
  `/package.json` and `/.claude/settings.local.json`; they now return 403.
- **Container definition:** docs disagree on `image` and `images.base`. With
  `schedulingPolicy: "durable-object"`, cf 1.4.0 takes `images.base`, and the instance type is
  passed to `container.start()`, not to `defineContainer()`.
- **`overrides` for `@emnapi/runtime`:** npm hoists 1.11.3, which breaks `@astrojs/astro2tsx`
  0.1.6 and so `astro check`. Remove it when a clean `npm ci` type-checks without it.
  `npm ls` reports `@img/sharp-wasm32` as "extraneous overridden".
- **Node 22.23.4:** astro 7.4.2 and later require it, for the October 2026 Node.js security
  releases (withastro/astro#18475).

## Dependency audit

`npm audit` reports 5 findings (2 high, 3 moderate), all in one chain: astro 7.5.4 > svgo 4.1.0 >
css-select 6.0.0 > css-what 7.0.0 and domutils 3.2.2. They concern CPU or stack exhaustion on
deeply nested documents, and CSS injection in css-what. They are build-time packages: the built
page ships no JavaScript, and Milestone 0 has no SVG input. No fixed svgo release exists yet. CI
does not gate on `npm audit`. Do not run `npm audit fix --force`; it downgrades Astro to 5.15.9.

Checked again in Milestone 2: the same 5 findings. The SVG diagrams are written in this
repository and do not go through svgo, and no script is shipped to browsers.

## Follow-up for Milestone 3

`/healthz` runs before every API request (`ApiContainer.fetch` in `worker/src/container.ts`
awaits the readiness check each time). Decide whether to skip it once the container is known to
be ready.
