---
lang: en
slug: openai-sdk-cloudflare
order: 5
title: "One question for several AI models"
summary: "A Go program sends the same question to a list of models through Cloudflare AI Gateway and shows the time, the token count and the answer. A learning project."
date: "May 2026"
stack: ["Go", "openai-go", "Cloudflare AI Gateway"]
repo: "https://gitlab.com/ai-agents-dev/openai-sdk-cloudflare"
status: draft
sources: ["project-facts.md, section 5"]
diagram:
  alt: "Diagram. The Go program takes the list of models from a JSON file and sends the question through the OpenAI library for Go to Cloudflare AI Gateway. From there it goes to the OpenAI, Google and Workers AI models in turn. The Workers AI model in the list does not work. The repository records no successful answer from the other models."
  labels:
    list: ["Model list", "JSON file"]
    program: ["Program", "one Go file"]
    library: ["openai-go", "the OpenAI library"]
    gateway: ["AI Gateway", "Cloudflare address"]
    openai: ["OpenAI", "no recorded answer"]
    google: ["Google", "no recorded answer"]
    workers: ["Workers AI", "does not work"]
---

## Problem

Make a simple program that tests, from Go, different AI models offered through Cloudflare AI Gateway, a
single point of access to models from different companies.

## Approach

- The list of models is a separate file. It now has three: OpenAI, Google and Workers AI.
- The program sends the same question to each model in turn.
- For each one it shows the response time, the token count and the answer.
- If one model does not answer, the check goes on to the next.

## Architecture

One Go file (134 lines) and a list of models in JSON. It uses the official OpenAI library for Go, pointed
at Cloudflare's address that is compatible with OpenAI.

## Results

There are no measured results. The repository records no successful answer from any model: it describes
only a run with fake keys, where every request returned an error.

## Limitations

- The Workers AI model in the list does not work: the program does not send a header it needs.
- Requests go one at a time, and there is no streaming output.
- There are no automated tests.

## Links

- [Code on GitLab](https://gitlab.com/ai-agents-dev/openai-sdk-cloudflare)
