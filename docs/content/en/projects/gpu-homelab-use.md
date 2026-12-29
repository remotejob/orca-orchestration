---
lang: en
slug: gpu-homelab-use
order: 2
title: "An AI model on an old 8 GB graphics card"
summary: "The Gemma 4 12B language model runs on a home computer with a Radeon RX 570 graphics card. I set up a model server and compared it with Ollama: the same test takes 175 seconds instead of 232."
date: "December 2026"
stack: ["Linux", "llama.cpp", "Vulkan", "Plinth", "Ollama", "systemd", "Bash"]
repo: "https://gitlab.com/development-ai/gpu-homelab-use"
status: draft
sources: ["project-facts.md, section 6", "CV: «Избранные AI-проекты»"]
diagram:
  alt: "Diagram. A request in the OpenAI or Anthropic format reaches Plinth, which checks the key. Then llama.cpp runs the model on the graphics card through Vulkan. Separately, a service blanks the screen when idle."
  labels:
    request: ["Request", "OpenAI or Anthropic format"]
    plinth: ["Plinth", "checks the key"]
    llama: ["llama.cpp", "through Vulkan"]
    card: ["Graphics card", "runs the model"]
    service: ["Separate service", "watches for idle time"]
    screen: ["Screen", "goes blank when idle"]
---

## Problem

Find out what one old consumer graphics card with 8 GB of memory can do when a language model runs on it
at home instead of in the cloud, and record every change made to the computer.

Running a trained model is called inference.

## Approach

- I checked the graphics card, the driver and the computing software under load.
- I found the cause of high power use when idle, a lit 4K screen, and worked around it.
- I removed ROCm settings that had no effect.
- I installed the Plinth model server. It is a third-party project. I checked the downloaded files
  against published checksums.
- I compared Plinth with Ollama on the same model file and switched to Plinth.

## Architecture

One Linux computer:

1. **Plinth** accepts requests in the OpenAI and Anthropic formats and checks the access key.
2. **llama.cpp** runs the model on the graphics card through Vulkan.
3. **A separate service** blanks the screen when idle to reduce power use.

## Results

These are my own measurements on one graphics card, with 2–3 runs per case. The numbers come from the
project's README.

| Measurement | Ollama, whole model on the graphics card | Plinth |
| --- | --- | --- |
| Whole test | 232 s | 175 s |
| Answer to a short prompt, tokens per second | 19.1 | 20.0 |
| Answer to a long prompt, tokens per second | 16.1 | 17.7 |
| Reading the prompt, tokens per second | 87.2 | 111.3 |

A token is a small piece of text, often part of a word.

With Ollama's default settings the test took 260 seconds, but then only 45 of the model's 49 layers ran
on the graphics card, so that number cannot be compared directly with 175.

Power use when idle fell from about 46 to 32 W.

## Limitations

- One computer, one graphics card, few repetitions.
- The test script and the raw measurement logs are not in the repository, so the runs cannot be repeated
  exactly.
- Why Plinth reads prompts faster has not been established.
- ROCm, AMD's computing toolkit, does not work on this card.
- There are no automated tests.

## Links

- [Code and notes on GitLab](https://gitlab.com/development-ai/gpu-homelab-use)
