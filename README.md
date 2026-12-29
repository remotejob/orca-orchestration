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

Status: Milestone 0 (foundation). The page is a placeholder and nothing is deployed.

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

- page: <http://localhost:5173/>
- API: `curl http://localhost:5173/api/v1/hello` returns
  `{"message":"hello from go","gateway":{"value":"gateway-ok"}}`

Restart `npm run dev` after changing anything in `web/` or `api/`. Stop it with Ctrl+C.

## Deploying

Nothing in this setup deploys. **`cf deploy` without `--dry-run` uploads to, and changes, a real
Cloudflare account** if you are logged in.

## Checks

```bash
npm run lint
npm run typecheck
npm test
npm run build                                    # Astro build and cf build
npx --no-install cf deploy --prebuilt --dry-run  # validates only, uploads nothing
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
| `worker/` | Edge Worker, container Durable Object, bindings gateway |
| `api/` | Go service, Dockerfile, OpenAPI description |
| `cloudflare.config.ts` | Worker and container configuration |
| `vite.config.ts` | Dev server and Worker bundling |
| `docs/` | Notes and evidence |

## Troubleshooting

- `EMFILE: too many open files, watch ...`: the host has no free inotify instances. The server
  still works.
- Port 5173 is taken: the server picks another port and prints it.
- API answers 503: the container did not start. Check that Docker is running and read the
  `npm run dev` output.

Under `cf dev` the container cannot reach public hosts, but it can reach services on your Docker
host. See [the spike notes](docs/spike-m0.md).

## License

[MIT](LICENSE)
