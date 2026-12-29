# Project fact sheets

Source material for the five case studies. Collected 2026-12-29 by reading four public repositories
under <https://gitlab.com/ai-agents-dev> and one under `development-ai`. No project code was run, so test
results, timings and "it works" statements are **what the repository says**, not something checked
here.

How to read the sources: `file:line` is a path inside that project's repository at the commit named
in its section. "git log" means the commit history at that commit. "GitLab API" means project or
pipeline metadata.

| Repository (`gitlab.com/ai-agents-dev/…`) | Commit read |
| --- | --- |
| `ai-agents-in-go` | `e73e7c605733fa10e0a7755d7591ebde1a1fb513` |
| `simple-harness-agent` | `e23423e767001daf0c03bab51fad5c538a448743` |
| `sandbox-sdk-cloudflare` | `0711dec0bd834e6dadee86703f7f0f45fb2747ee` |
| `openai-sdk-cloudflare` | `5373be9cbb1014bab07dce09b88fcb035cfb5346` |
| `gitlab.com/development-ai/gpu-homelab-use` (different group) | `6f716d5a99ae2c58a8d4c4f8c9e9d8d8e5953e72` |

Every `file:line` or heading below refers to the repository of its section at this commit.

## Read first

1. **No project reports an accuracy or business result.** The numbers that exist are counts and
   times from the author's own runs.
2. **None of these repositories has a licence file** (file list of each repository). Do not call them
   open source. "Public on GitLab" is accurate.
3. **Do not copy into site content** network addresses, user or host names, e-mail addresses, or
   account and resource IDs from the repositories.
4. The site uses "Aleksander Mazurov" in English and "Алекс Мазуров", as in the CV, in Russian.

---

## 1. ai-agents-in-go

Commit `e73e7c6`. Link: <https://gitlab.com/ai-agents-dev/ai-agents-in-go> (public, GitLab API).

**Dates:** 28 commits, 2026-12-26 to 2026-12-27 (git log).

**Problem.** Build a minimal AI agent in Go around a shell, following an article (`README.md:3-4`,
`DECISIONS.md:3`). The article itself is not in the repository or linked (`DECISIONS.md:3`).

**Approach**
- A loop: ask the model what to do, run the tools it picks, return the results, repeat until it
  calls `finish` or answers in text (`README.md:3-5`); at most 50 steps (`internal/agent/agent.go:17`).
- One working tool, `bash`, plus small tools for memory (`README.md:6`, `DECISIONS.md:9-10`).
- Terminal chat that asks before each command; a one-off task does not ask (`README.md:8-9`).
- Short-term memory: old messages become a model-written summary when about half the context is
  used; the user's messages, newest output and working notes are kept (`README.md:66-75`).
- Long-term memory: facts as lines in Markdown files; changes are guarded in code
  (`README.md:83-88`, `DECISIONS.md:136-147`).
- Failed model calls are retried (`ARCHITECTURE.md:35-36`).
- API keys are removed from the environment of commands (`DECISIONS.md:86-94`).

**Architecture.** `main.go` → `internal/chat` → `internal/agent` → `internal/llm` and
`internal/tool`, with `internal/memory` adding tools and prompt text (`ARCHITECTURE.md:5-23`).
Model clients sit behind one `Model` interface: OpenAI-compatible (Ollama, Plinth) and Anthropic
Messages (a Cloudflare router) (`ARCHITECTURE.md:73-82`).

**Stack.** Go 1.26.6, `go-openai`, Bubble Tea, Glamour, `godotenv` (`go.mod`,
`DECISIONS.md:128-130`). Linux and macOS only (`ARCHITECTURE.md:104`).

**Tests.** 59 Go test functions (counted in `*_test.go`); `go vet` and `go test -race`
(`README.md:181-183`). GitLab pipelines on 2026-12-26 show success (GitLab API); CI was later turned
off, the file is `.gitlab-ci.yml.bak` (`WORK_JOURNAL.md`, 2026-12-26 "Done").

**Measured results** (author's manual runs, few repetitions, `WORK_JOURNAL.md` "Test runs")
- Primes task: `gpt-oss-120b` via the router passed 2 of 2 in 5–12 s; `qwen3.5:4b` on CPU passed
  1 of 1 in 121 s; `gemma-4-26b-a4b-it` and `glm-4.7-flash` via the router each passed 2 of 2,
  in 6–11 s and 10–12 s. The journal says the router may have answered the `gemma-4-26b` requests
  with `gpt-oss-120b` (not confirmed, "Findings"), so do not present it as a separate result.
- Memory test with an 8192-token context, one run each: without the new memory code
  `gpt-oss-120b` lost all four facts; the final version kept all of them on both models tried.

**Limitations**
- No sandbox: commands run with the user's permissions (`ARCHITECTURE.md:90-91`).
- Long tasks with a small context are unreliable; models may invent details
  (`ARCHITECTURE.md:93-94`; `WORK_JOURNAL.md` long-task table).
- The answer is not checked: a run can exit 0 with a wrong or incomplete answer
  (`ARCHITECTURE.md:98`).
- Not tried on macOS (`WORK_JOURNAL.md` "Open").

**Missing:** licence; link to the source article; any benchmark beyond the manual runs; screenshot
or demo.

---

## 2. Not used

The project first listed here is not on the site. The other numbers stay, because the texts cite them.

---

## 3. simple-harness-agent

Commit `e23423e`. Link: <https://gitlab.com/ai-agents-dev/simple-harness-agent> (public, GitLab
API).

**Dates:** 3 commits, all 2026-08-23 (git log). Changelog version 0.1.0, 2026-08-23
(`CHANGELOG.md:8`).

**Problem.** A minimal agent harness in TypeScript, "a foundation, not a framework"
(`README.md:3-4`, `WORK_JOURNAL.md:8-9`).

**Approach**
- A tool-use loop with four tools: read, write and edit files, run shell commands
  (`README.md:61-66`).
- File tools stay inside the working directory; writes and shell commands ask first and are refused
  when there is no terminal, unless `--yes` is given (`README.md:91-96`).
- No build step: Node runs the TypeScript directly (`WORK_JOURNAL.md:13-19`).
- One runtime dependency, the Anthropic SDK (`package.json`, `WORK_JOURNAL.md:21-23`).

**Architecture.** `config.ts` (settings), `tools.ts`, `agent.ts` (the loop, which yields events),
`cli.ts` (terminal) (`README.md:70-75`).

**Stack.** TypeScript, Node ≥ 23.6, `@anthropic-ai/sdk` (`package.json`). Works with endpoints that
speak the Anthropic Messages API only (`README.md:51`).

**Size.** About 355 lines of source (`README.md:4`; the four files total 355 lines).

**Tests.** `node --test`, 5 tests (`test/agent.test.ts`); the journal records 5/5 passing, a clean
type check and one live run (`WORK_JOURNAL.md:61-63`). No CI.

**Measured results:** none. The project has no benchmark.

**Limitations**
- No streaming, saved conversations, retries, token accounting or other providers
  (`README.md:113-115`).
- Shell commands are not confined to the working directory; the protection is the question to the
  user (`README.md:93-96`). The file-path check is by path text (`src/tools.ts:17-22`).

**Missing:** measured results; licence.

---

## 4. sandbox-sdk-cloudflare

Commit `0711dec`. Link: <https://gitlab.com/ai-agents-dev/sandbox-sdk-cloudflare> (public, GitLab
API).

**Dates:** 3 commits, all 2026-05-22 (git log).

**Problem.** Try the Cloudflare Sandbox SDK, which runs code in isolated containers, with a minimal
Worker deployed to production (`WORK_JOURNAL.md:13`, `README.md:11`).

**Approach.** A Worker with three routes: a health text, `/run` (runs a fixed `echo` command in the
container) and `/file` (writes and reads back a fixed file) (`src/index.ts`, `README.md:19-23`).
It does **not** accept code from visitors, so do not describe it as a service that runs untrusted
code; that is the SDK's purpose (`README.md:11`), not something this demo exposes.

**Architecture.** Request → Worker → Sandbox Durable Object → container, `lite` instance, at most
one (`README.md:29-44`).

**Stack.** TypeScript, `@cloudflare/sandbox` 0.10.2, Wrangler, Docker image
`cloudflare/sandbox:0.10.2` (`package.json`, `Dockerfile`, `wrangler.jsonc`).

**Tests:** none (file list). The journal records a clean type check and a successful dry run
(`WORK_JOURNAL.md:62-63`).

**Measured results:** none.

**Deployment.** Recorded as deployed on 2026-05-22 (`WORK_JOURNAL.md:71-80`); the address is in
`README.md:5`. Checking the live routes is listed as a next step (`WORK_JOURNAL.md:86`), and the
address was **not opened** for this file.

**What was learned** (`README.md:156-162`): SQLite migrations are required; preview routing must
come first; the image must come from Docker Hub.

**Limitations.** Fixed commands only, one shared sandbox instance (`src/index.ts`,
`wrangler.jsonc`). No authentication (`src/index.ts`).

**Missing:** tests; results; confirmation that the deployment is still up; licence. The site
does not link to the live address.

---

## 5. openai-sdk-cloudflare

Commit `5373be9`. Link: <https://gitlab.com/ai-agents-dev/openai-sdk-cloudflare> (public, GitLab
API).

**Dates:** 2 commits, both 2026-05-23 (git log); the journal dates the first session 2026-05-22
(`WORK_JOURNAL.md:5`).

**Problem.** A simple project to test different AI models offered through Cloudflare AI Gateway,
from Go (`WORK_JOURNAL.md:11-12`).

**Approach.** Send one prompt to each model in `models.json`, one after another, with the official
`openai-go` SDK pointed at Cloudflare's OpenAI-compatible endpoint; print time, token counts and the
answer; a failing model does not stop the run (`README.md:3-9`, `README.md:119-122`).

**Architecture.** One file, `main.go` (134 lines), and a JSON model list (`main.go`, `models.json`).

**Stack.** Go 1.26.2, `openai-go` v3.37.0 (`go.mod`), Cloudflare AI Gateway.

**Tests:** none (file list). The journal records clean `go vet` and `go build` and a run with fake
credentials that returned HTTP 404 for every model (`WORK_JOURNAL.md:96-98`).

**Measured results:** none. **The repository records no successful call to any model.**

**Limitations**
- The shipped list has three models: one OpenAI, one Google, one Workers AI (`models.json`). Other
  providers named in the README are what the endpoint accepts, not something shown here.
- The Workers AI entry fails, because a required header is not sent (`README.md:110-115`).
- No streaming and no parallel requests (`README.md:126-127`).

**Note:** the GitLab description and README say "many models"; keep the case study to what the list
and code show.

**Missing:** tests; a recorded successful run or comparison output; licence.

---

## 6. gpu-homelab-use

Commit `6f716d5a99ae2c58a8d4c4f8c9e9d8d8e5953e72`. Link:
<https://gitlab.com/development-ai/gpu-homelab-use> (public, GitLab API; note the group differs from
the other four). Read on 2026-12-29; nothing was run.

**Dates:** 4 commits, all 2026-12-17 (git log). Some commits are marked as co-authored by an AI
model (git log, `Co-Authored-By`).

**Problem.** Find out what one old consumer GPU (Sapphire RX 570 8 GB) can do for local LLM
inference, and record the changes made to the host (`README.md:1-13`, `MYPROMTS.md`).

**Approach**
- Audit of the card, driver and compute stacks under load (`WORK_JOURNAL.md` "GPU capacity audit").
- Found and worked around high idle power caused by a lit 4K console (`WORK_JOURNAL.md` "Fix: high
  idle power").
- Removed ROCm settings that had no effect (`WORK_JOURNAL.md` "Cleanup").
- Installed a model server (Plinth), checked downloads against published digests because it used
  third-party mirrors by default, compared it with Ollama on the same model file, and switched
  (`WORK_JOURNAL.md` "Plinth").

**Architecture.** One Linux host: a `systemd` service runs the Plinth gateway, which accepts OpenAI
and Anthropic style requests with an access key and passes them to llama.cpp on Vulkan; a second
service blanks the idle console (`host/`, `README.md` "Model server").

**Stack.** llama.cpp (Vulkan), Plinth 0.1.26, Ollama 0.33.3 for comparison, `gemma-4-12b-it` Q4_K_S,
Bash, systemd, Linux `amdgpu` (`README.md` "Model server", "Hardware at a glance"). Plinth is a
third-party project, not the author's (`README.md:13`, `WORK_JOURNAL.md` "Plinth").

**Tests:** none; no CI, no pipelines (file list, GitLab API).

**Measured results** (the author's own runs, one card, `README.md:54-72`)

| | Ollama default | Ollama, all layers on GPU | Plinth |
| --- | --- | --- | --- |
| Layers on GPU | 45/49 | 49/49 | 49/49 |
| Generation, short prompt, tokens/s | 14.7 | 19.1 | 20.0 |
| Generation, 3.7k-token prompt, tokens/s | 12.8 | 16.1 | 17.7 |
| Prompt processing, tokens/s | 87.7 | 87.2 | 111.3 |
| Benchmark wall time | 260 s | 232 s | 175 s |

- **Source of 175 s and 260 s:** `README.md:68`, row "Benchmark wall time", and nowhere else. The
  journal's copy of the table (`WORK_JOURNAL.md:133-140`) has no wall-time row, and no benchmark
  script or raw log is in the repository (`.gitignore` excludes logs).
- The method: temperature 0, seed 1, one backend at a time; 3 runs of 512 tokens on a short prompt
  and 2 runs of 256 tokens on a 3.7k-token prompt (`WORK_JOURNAL.md:127-131`).
- **175 s against 260 s is not like for like.** Ollama's default kept 4 layers on the CPU and had
  flash attention off (`README.md:70-72`). With all layers on the GPU the time is 232 s. **The headline
  comparison is 175 s against 232 s**, both with all layers on the GPU. 260 s may appear only with
  its settings (45 of 49 layers on the GPU).
- Idle power after the console fix: about 46 W to 32 W (`README.md:91`).

**Limitations**
- One host and one card; 2 or 3 runs per case.
- Why Plinth is faster at prompt processing is a guess: the flash-attention setting could not be
  confirmed (`README.md:71-72`, `WORK_JOURNAL.md:144-146`).
- ROCm does not work on this card (`README.md:52`).

**Missing:** licence; benchmark script and raw logs; tests. It points to a second repository,
`different-tests/gpu-install-old-pc`, which was **not read**.
