---
lang: en
slug: sandbox-sdk-cloudflare
order: 4
title: "Trying the Cloudflare Sandbox SDK"
summary: "A small service that runs a preset command in an isolated Cloudflare container. A learning project."
date: "May 2026"
stack: ["TypeScript", "Cloudflare Workers", "Cloudflare Sandbox SDK", "Docker"]
repo: "https://gitlab.com/ai-agents-dev/sandbox-sdk-cloudflare"
status: draft
sources: ["project-facts.md, section 4"]
diagram:
  alt: "Diagram. A request reaches the Worker. The Worker turns to the Durable Object, which manages the sandbox, and one container of size lite runs the command."
  labels:
    request: ["Request", "/run or /file"]
    worker: ["Worker", "receives the request"]
    object: ["Durable Object", "manages the sandbox"]
    container: ["Container", "one, size lite"]
---

## Problem

Try the Cloudflare Sandbox SDK, a toolkit that runs code in isolated containers, on a small service and
take it as far as deployment.

## Approach

The service has three addresses:

- a check that it is running;
- `/run` executes one preset command in the container;
- `/file` writes a preset file and reads it back.

The service does not accept code from visitors.

## Architecture

1. **The Worker** receives the request.
2. **The Durable Object** manages the sandbox.
3. **The container** runs the command. There is one, of the smallest size, `lite`.

## Results

There are no measured results. According to the project's notes, the service was deployed on 22 May 2026.
Checking the live addresses was left as a next step.

What the project taught: the Sandbox needs SQLite migrations, preview requests must be handled before
other addresses, and the container image must come from Docker Hub.

## Limitations

- Preset commands only, and one shared sandbox.
- No access control.
- No automated tests.

## Links

- [Code on GitLab](https://gitlab.com/ai-agents-dev/sandbox-sdk-cloudflare)
