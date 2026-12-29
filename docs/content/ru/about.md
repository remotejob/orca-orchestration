---
lang: ru
page: about
path: /about/
title: "Опыт и навыки: Алекс Мазуров"
description: "Опыт работы с 1998 года, навыки с числом лет, другие AI-проекты и языки."
status: draft
sources:
  - "CV: все разделы"
heading: "Опыт и навыки"
jobs:
  - years: "С 2018"
    role: "Программист-фрилансер"
    work: "Backend и инфраструктура, последние четыре года — AI"
  - years: "2017–2018"
    role: "Программист"
    place: "Middlesex University, Лондон, Англия"
    work: "Big data в проекте ЕС"
  - years: "2015–2017"
    role: "Программист-фрилансер"
    place: "Ханко, Финляндия"
  - years: "2009–2015"
    role: "Программист"
    place: "Krasava Oy, Эспоо, Финляндия"
    work: "Телекоммуникации и веб"
  - years: "1998–2009"
    role: "Программист"
    place: "X-Phone-Com Oy, Хельсинки, Финляндия"
    work: "Телекоммуникации"
skills: # навык: опыт в годах
  - group: "AI и machine learning"
    items:
      "PyTorch": 4
      "Hugging Face Transformers": 4
      "fine-tuning моделей": 4
      "NLP": 4
      "LLM APIs": 2
      "AI-агенты": 2
      "prompt engineering": 2
      "RAG": 1
      "MCP servers": 1
  - group: "Программирование"
    items:
      "Go": 10
      "Java": 5
      "Python": 4
      "JavaScript": 3
      "C": 2
      "TypeScript": 1
  - group: "Инфраструктура"
    items:
      "Linux": 10
      "Git": 10
      "Docker": 8
      "Kubernetes": 5
      "GitLab CI/CD": 5
      "Helm": 2
      "Terraform": 2
      "GitHub Actions": 2
  - group: "Облачные платформы"
    items:
      "Google Cloud": 10
      "DigitalOcean": 8
      "Cloudflare": 6
      "Oracle Cloud": 4
      "AWS": 3
      "Yandex Cloud": 2
  - group: "Базы данных и messaging"
    items:
      "MySQL": 10
      "SQLite": 10
      "PostgreSQL": 5
      "MongoDB": 2
      "NATS": 2
  - group: "Observability (наблюдение за работой систем)"
    items:
      "Grafana": 3
      "Prometheus": 3
      "Loki": 3
      "OpenTelemetry": 2
      "Grafana Tempo": 2
      "Jaeger": 2
languages: "Русский (родной), английский (C1), итальянский (C1)"
---

Создаю AI-агентов и инфраструктуру, на которой они работают. За плечами десять лет работы с backend и
инфраструктурой: сервисы на Go, Linux, Docker, Kubernetes и крупные облачные платформы. Последние
четыре года работаю в сфере AI: интеграция LLM, AI-агенты, fine-tuning моделей и MLOps.

Пишу код с Claude Code и слежу за тем, чтобы он был протестирован, описан и готов к запуску.

## Другие AI-проекты

**Проверка счёта за LLM (2026).** Тестовое задание от работодателя. Пересчитал стоимость 30 980
запросов к DeepSeek по логу роутера и нашёл три ошибки в расчёте цены, которые объясняют всю разницу.
Одна из них: reasoning tokens (токены, которые модель тратит на рассуждение) посчитаны дважды.
[Код на GitLab](https://gitlab.com/hh-tasks/139305346)

**Локальный inference на видеокарте с 8 ГБ (2026).** Inference — это запуск готовой модели. Gemma 4 12B
работает на Radeon RX 570 через llama.cpp на Vulkan. Тест проходит за 175 секунд, а в Ollama с той же
моделью целиком на видеокарте — за 232. API в домашней сети совместим с OpenAI и Anthropic.
[Подробнее о проекте](/projects/gpu-homelab-use/)

**Языковые модели и классификация текста (2020–2022).** Сравнил BERT, RoBERTa и XLM-RoBERTa в задаче
распознавания намерений пользователей чат-бота, обучал модели на GPU в Kaggle, запустил классификатор
на FastAPI. Опубликовал на Hugging Face модели на основе GPT-2, DistilGPT-2, T5 и BERT.
[mlbottransformers](https://gitlab.com/remotejob/mlbottransformers),
[callmebert](https://gitlab.com/remotejob/callmebert)
