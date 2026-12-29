# Changelog

Notable changes to this project. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Nothing has been tagged or released yet, so the entries are grouped by commit. The reasons behind the changes
are in [WORK_JOURNAL.md](WORK_JOURNAL.md).

## [Unreleased]

### 2026-12-29: Portrait ([47250bf])

#### Added

- The owner's portrait on the home page, in two sizes, with a text alternative in both languages.

### 2026-12-29: Bilingual site, Milestones 1 and 2 ([6f3a436])

#### Added

- Home, projects, five case studies, about, contact and 404 pages in Russian (`/`) and English (`/en/`).
- Content schemas: a missing field or translation fails the build.
- The «Маршрут» design with self-hosted Golos Text, and architecture diagrams with text alternatives.
- Canonical and `hreflang` links, sitemap, structured data and social images. `SITE_URL` sets the address.
- Browser tests with Playwright and axe, also run in the pull request workflow.
- `PRODUCT.md`, `DESIGN.md`, sources for the project texts and the three design directions.

#### Changed

- The full site replaces the placeholder page.
- Unknown paths get the nearest 404 page, so `/en/...` gets the English one.

#### Security

- Security headers on static files, with a CSP that allows only the site's own files.

### 2026-12-29: Foundation, Milestone 0 ([3a42c99])

#### Added

- Prerendered Astro placeholder page.
- TypeScript edge Worker with a Durable Object that starts the API container and waits until it is ready.
- Go API with `/healthz` and `/api/v1/hello`, in a non-root distroless image, with an OpenAPI description.
- Bindings gateway: the container calls the Worker through `http://bindings.internal`.
- Pull request workflow with TypeScript, Go and image checks and a dry-run deployment.
- README for local setup, MIT license and the spike notes in `docs/spike-m0.md`.

[Unreleased]: https://github.com/remotejob/orca-orchestration/commits/main
[47250bf]: https://github.com/remotejob/orca-orchestration/commit/47250bf
[6f3a436]: https://github.com/remotejob/orca-orchestration/commit/6f3a436
[3a42c99]: https://github.com/remotejob/orca-orchestration/commit/3a42c99
