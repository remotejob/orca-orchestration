---
lang: en
slug: ai-agents-in-go
order: 1
title: "An AI agent in Go without a framework"
summary: "A program that takes a task in plain text, runs terminal commands by itself and reports the result. In chat it asks before running commands, until the user allows all."
date: "December 2026"
stack: ["Go", "go-openai", "Bubble Tea", "OpenAI API", "Anthropic API"]
repo: "https://gitlab.com/ai-agents-dev/ai-agents-in-go"
status: draft
sources: ["project-facts.md, section 1", "CV: «Избранные AI-проекты»"]
diagram:
  alt: "Diagram. You type a task in the chat, and the chat passes it to the agent. The agent works in a loop: it asks the model, runs tools and returns the result to the model, for at most 50 steps. The memory is connected to the agent and keeps facts between runs."
  labels:
    you: ["You", "type a task"]
    chat: ["Chat", "asks for permission"]
    agent: ["Agent", "runs the loop"]
    model: ["Model", "decides what to do"]
    tools: ["Tools", "run commands"]
    result: ["Result", "returns to the model"]
    memory: ["Memory", "facts between runs"]
    loop: ["In a loop", "at most 50 steps"]
---

## Problem

Build a small AI agent in Go around the command line, without a ready-made framework, following an idea
from an article.

An AI agent is a program in which a language model does not only answer in text but also takes actions.
Here the actions are terminal commands.

## Approach

- The agent works in a loop: it asks the model what to do, carries out the chosen action and returns
  the result to the model. This repeats until there is an answer, for at most 50 steps.
- There is one main tool, the bash command line, plus small tools for memory.
- In chat the agent asks before running commands, until the user allows all. In one-off task mode it does not ask.
- When about half of the context (the amount of text the model can see at once) is used, old messages
  are replaced with a short summary. The user's messages are kept.
- Facts needed between runs are stored in Markdown files.
- API keys are removed from the environment of the commands the agent runs.

## Architecture

1. **The chat** in the terminal takes the task and asks for permission.
2. **The agent** runs the loop of model, action and result.
3. **The model client** sits behind one interface. There are two versions: one for APIs compatible with
   OpenAI and one for the Anthropic Messages API.
4. **The tools** run commands.
5. **The memory** adds its own tools and text to the request to the model.

## Results

These are manual runs with few repetitions, not a benchmark.

- A prime numbers task: the `gpt-oss-120b` model succeeded in 2 runs out of 2 in 5–12 seconds, and
  `qwen3.5:4b` on a CPU in 1 out of 1 in 121 seconds.
- A memory test with a small context (8192 tokens), one run each: without the new memory code
  `gpt-oss-120b` lost all four facts. The final version kept all four on both models tried.
- The project has 59 test functions.

## Limitations

- There is no sandbox: commands run with the user's permissions.
- API keys are removed from the environment of commands, but a command can still read them from the
  `.env` file or from the process itself.
- Long tasks with a small context are unreliable, and the model may invent details.
- The model's answer is not checked: the program can finish without an error and still be wrong.
- It is meant for Linux and macOS but has not been tried on macOS.

## Links

- [Code on GitLab](https://gitlab.com/ai-agents-dev/ai-agents-in-go)
