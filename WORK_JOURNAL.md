# Work journal

What was done, why, what was learned and what is still open. Newest entry first. The list of changes is in
[CHANGELOG.md](CHANGELOG.md); the current design is in [ARCHITECTURE.md](ARCHITECTURE.md).

To add an entry, copy this:

```markdown
## YYYY-MM-DD: Title

**Done:**
**Decided:** (with the reason)
**Learned:**
**Open:**
```

## 2026-12-29: Milestones 0 to 2

Reconstructed from the Git history, issue #1 and the documents in this repository.

### Foundation (Milestone 0, 3a42c99)

**Done:** Astro, the Worker and a Go container run together under `cf dev`. Later the same day this version was
deployed by hand with the owner's approval.

**Decided:**

- The container has no public internet access and calls Cloudflare only through the Worker, so it needs no API
  token.
- Static pages do not depend on the container.

**Learned:**

- `cf build` fails at the root of an npm workspace unless `"."` is itself listed as a workspace.
- By default the dev server served repository files, including local agent settings. `server.fs` in
  `vite.config.ts` now prevents that.
- Under `cf dev` the container can reach services on the Docker host despite `enableInternet: false`.
- npm hoists a version of `@emnapi/runtime` that breaks `astro check`; an `overrides` entry works around it.
- The first API request after deployment took 5.4 s including container start, later ones 0.07-0.12 s.

### Design and site (Milestones 1 and 2, 6f3a436)

**Done:** Texts in two languages, three visual directions, the full site and its browser tests. Deployed by hand
from `main`; every live file matched the build.

**Decided:**

- The owner chose direction B, «Маршрут»: the fastest to find things in and the strongest on a phone. Its cost is
  one theme only and less room for technical detail on the first screen.
- Recruiters are the primary readers, technical hiring managers the secondary ones.
- The site is in Russian and English, although issue #1 listed i18n as out of scope for v1.
- No publications page in the first version, although issue #1 has one.
- `gpu-homelab-use` replaced `cef-classification-agent` among the five case studies.
- Pages stay `noindex` until launch.

**Learned:**

- For some minutes after a deployment, some requests still get the previous version, and a new page can load
  without its stylesheet. Wait before checking.
- `npm audit` reports 5 findings in Astro's build-time dependencies, with no fixed svgo release. Do not run
  `npm audit fix --force`: it downgrades Astro.

### Portrait (47250bf)

**Done:** The owner supplied a photo, and it was added to the home page. It must not push the signs off the first
screen of a phone.

### Open

- CI had not run on any of these three commits: it starts only on pull requests, and they went straight to `main`.
  The pull request that adds this journal is the first to start it.
- The repository does not record whether 47250bf has been deployed.
- `/healthz` is checked before every API request. Decide in Milestone 3 whether to skip it once the container is
  ready.
- The rollout of a new image to a running container has not been tested, and the code does not handle it.
- The checkboxes in issue #1 are all still empty, although Milestones 0 to 2 are built.
- Decisions for the owner: production domain, how contact messages are delivered and how long they are kept,
  monthly spending cap.
- Next: Milestone 3, contact form, spam protection and analytics.
