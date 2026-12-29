---
lang: en
slug: simple-harness-agent
order: 3
title: "A minimal base for an AI agent in TypeScript"
summary: "About 355 lines of code that give a language model four actions: read, create and edit files, and run commands."
date: "August 2026"
stack: ["TypeScript", "Node.js", "Anthropic SDK"]
repo: "https://gitlab.com/ai-agents-dev/simple-harness-agent"
status: draft
sources: ["project-facts.md, section 3"]
diagram:
  alt: "Diagram. The cli terminal interface and the config settings lead to the agent file. It works in a loop: it asks the model through the Anthropic Messages API, runs one of the four tools from the tools file and returns the result to the model."
  labels:
    cli: ["cli", "terminal interface"]
    config: ["config", "settings"]
    agent: ["agent", "runs the loop"]
    model: ["Model", "Anthropic Messages API"]
    tools: ["tools", "the four tools"]
    result: ["Result", "returns to the model"]
---

## Problem

Make a minimal base for an AI agent in TypeScript that can be developed further. It is a starting point,
not a framework.

## Approach

- The model has four tools: read a file, create a file, edit a file, run a command.
- File access is limited to the working folder.
- The program asks for permission before writing and before running a command. If there is nobody to
  ask, the action is refused, unless the user agreed in advance.
- No build step is needed: Node.js runs the TypeScript directly.
- One external library is used at run time, the Anthropic SDK.

## Architecture

Four files:

1. **config**: settings
2. **tools**: the four tools
3. **agent**: the loop of model, tool and result, which reports every event
4. **cli**: the terminal interface

It works only with services that support the Anthropic Messages API.

## Results

There are no measured results: no benchmark was run. According to the project's notes, all 5 tests
passed, the type check was clean, and there was one run with a real model.

## Limitations

- No streaming output, saved conversations, retries after failures or token counting.
- Commands are not limited to the working folder. The protection here is asking the user.
- The working folder limit for files is checked by the text of the path, which is a simple check.

## Links

- [Code on GitLab](https://gitlab.com/ai-agents-dev/simple-harness-agent)
