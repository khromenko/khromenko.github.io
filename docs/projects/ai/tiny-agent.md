---
title: "Минимальный AI-агент с нуля (TinyAgent): 10 глав — инструменты, память, ReAct-цикл, LLM-судья"
---

# Минимальный AI-агент с нуля (TinyAgent): 10 глав — инструменты, память, ReAct-цикл, LLM-судья

**Период:** декабрь 2026 (21–25.12.2026). Книга «An Illustrated Guide to AI Agents» (M. Grootendorst, J. Alammar); самостоятельное прохождение на локальных моделях.
**Контекст:** hands-on по устройству AI-агентов «изнутри»: агент собирается по модулям, по главе на компонент, без фреймворков.
**Что сделал:** прошёл 10 глав — LLM и трассировка, reasoning через промпт, память и RAG, инструменты (function calling, MCP, skills), планирование (ReAct), оценка (бенчмарки + LLM-судья), суб-агенты как инструмент, мультимодальность, coding agent; локальные аналоги моделей из книги (`qwen3.5:4b`, `gemma3:4b`), GigaChat и DeepSeek подключены в `.env` для сравнения провайдеров; вёл форк по коммиту на главу, README с описанием локального прогона.
**Результат:** 10 глав пройдены, 13 коммитов; CLI-агент с 7 инструментами и `execute_python` запускается локально без внешнего API; разбор — в статье «Минимальный AI-агент (TinyAgent)».
**Стек:** Python 3.12, uv, httpx, Ollama (qwen3.5:4b, gemma3:4b, embeddinggemma-2), GigaChat, DeepSeek, Jupyter, MCP.
**Ссылка:** https://github.com/khromenko/llm-hands-on-tiny_agent
<figure class="shot"><img src="/images/Проект 11 - tiny-agent - cli.png" width="700" alt=""><figcaption>CLI собранного агента: модель, список инструментов, приглашение ввода.</figcaption></figure>

<figure class="shot"><img src="/images/Проект 11 - tiny-agent - trajectory.png" width="700" alt=""><figcaption>Фрагмент траектории из ноутбука (агент оркестратор делегирует часть задачи суб-агенту)</figcaption></figure>
