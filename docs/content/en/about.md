---
lang: en
page: about
path: /en/about/
title: "Experience and skills: Aleksander Mazurov"
description: "Work experience since 1998, skills with years, other AI projects and languages."
status: draft
sources:
  - "CV: all sections"
heading: "Experience and skills"
jobs:
  - years: "Since 2018"
    role: "Freelance programmer"
    work: "Backend and infrastructure, with the last four years in AI"
  - years: "2017–2018"
    role: "Programmer"
    place: "Middlesex University, London, England"
    work: "Big data in an EU project"
  - years: "2015–2017"
    role: "Freelance programmer"
    place: "Hanko, Finland"
  - years: "2009–2015"
    role: "Programmer"
    place: "Krasava Oy, Espoo, Finland"
    work: "Telecommunications and web"
  - years: "1998–2009"
    role: "Programmer"
    place: "X-Phone-Com Oy, Helsinki, Finland"
    work: "Telecommunications"
skills: # skill: years of experience
  - group: "AI and machine learning"
    items:
      "PyTorch": 4
      "Hugging Face Transformers": 4
      "model fine-tuning": 4
      "NLP": 4
      "LLM APIs": 2
      "AI agents": 2
      "prompt engineering": 2
      "RAG": 1
      "MCP servers": 1
  - group: "Programming"
    items:
      "Go": 10
      "Java": 5
      "Python": 4
      "JavaScript": 3
      "C": 2
      "TypeScript": 1
  - group: "Infrastructure"
    items:
      "Linux": 10
      "Git": 10
      "Docker": 8
      "Kubernetes": 5
      "GitLab CI/CD": 5
      "Helm": 2
      "Terraform": 2
      "GitHub Actions": 2
  - group: "Cloud platforms"
    items:
      "Google Cloud": 10
      "DigitalOcean": 8
      "Cloudflare": 6
      "Oracle Cloud": 4
      "AWS": 3
      "Yandex Cloud": 2
  - group: "Databases and messaging"
    items:
      "MySQL": 10
      "SQLite": 10
      "PostgreSQL": 5
      "MongoDB": 2
      "NATS": 2
  - group: "Observability (seeing how systems behave)"
    items:
      "Grafana": 3
      "Prometheus": 3
      "Loki": 3
      "OpenTelemetry": 2
      "Grafana Tempo": 2
      "Jaeger": 2
languages: "Russian (native), English (C1), Italian (C1)"
---

I build AI agents and the infrastructure they run on. I have ten years of backend and infrastructure
work behind me: services in Go, Linux, Docker, Kubernetes and the major cloud platforms. For the last
four years I have worked in AI: LLM integration, AI agents, fine-tuning and MLOps.

I write code with Claude Code and make sure that it is tested, documented and ready to run.

## Other AI projects

**Checking an LLM bill (2026).** A test assignment from an employer. I recalculated the cost of 30,980
requests to DeepSeek from a router log and found three pricing errors that explain the whole
difference. One of them: reasoning tokens (tokens the model spends on thinking) were counted twice.
[Code on GitLab](https://gitlab.com/hh-tasks/139305346)

**Local inference on a graphics card with 8 GB (2026).** Inference means running a trained model.
Gemma 4 12B runs on a Radeon RX 570 through llama.cpp on Vulkan. The test takes 175 seconds,
against 232 in Ollama with the same model fully on the card. The API on the home network is compatible with OpenAI and
Anthropic. [More about the project](/en/projects/gpu-homelab-use/)

**Language models and text classification (2020–2022).** I compared BERT, RoBERTa and XLM-RoBERTa at
recognising what chatbot users want, trained models on GPUs in Kaggle and ran a classifier on FastAPI.
I published models based on GPT-2, DistilGPT-2, T5 and BERT on Hugging Face.
[mlbottransformers](https://gitlab.com/remotejob/mlbottransformers),
[callmebert](https://gitlab.com/remotejob/callmebert)
