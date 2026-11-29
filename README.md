<div align="center">

![Python Developer AI — local LLM and structured memory](assets/banner.svg)

# Python Developer AI

**A Python backend combining persistent structured memory with a locally hosted language model.**

[![Python](https://img.shields.io/badge/Python-3.14%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![SQLite](https://img.shields.io/badge/SQLite-Persistence-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Status](https://img.shields.io/badge/Status-Experimental-C07B4B)](PROJECT_AUDIT.md)

[Technical reference](docs/TECHNICAL_REFERENCE.md) · [Project audit](PROJECT_AUDIT.md) · [Portfolio](https://ilmuratore.github.io/portfolio/projects/python-developer-ai/)

</div>

## Overview

**Python Developer AI** is an experimental backend for a Python-focused assistant. It stores concepts, lessons, corrections, code examples and recurring bugs in SQLite, then retrieves relevant records to contextualize responses from a separately running local language model.

The project distinguishes **persisted knowledge** from **model-generated answers**. It does not retrain a model when corrected and does not claim autonomous programming or self-improvement.

## Features

| Area | Implemented behavior |
| --- | --- |
| **Structured memory** | Store and query concepts, lessons, corrections, code examples and bug records. |
| **Search** | Textual retrieval of persisted knowledge. |
| **REST API** | FastAPI routes for memory resources, search, basic ask and chat. |
| **LLM connection** | HTTP client for a local OpenAI-compatible server such as LM Studio. |
| **Conversation** | Intent analysis, prompt construction and response composition for a single request. |
| **Health** | Database health endpoint and schema initialization on startup. |
| **Testing** | `pytest` tests; external-service integrations are marked separately. |

> [!IMPORTANT]
> The `/chat` endpoint is **single-turn**. SQLite knowledge persists, but there is no automatic conversation-history tracking, retraining or fully autonomous AI agent. Chat requires a separately started local LLM server.

## Technology stack

**Python 3.14+** · **FastAPI** · **Pydantic** · **SQLAlchemy** · **SQLite** · **httpx** · **uvicorn** · **uv** · **pytest**

## Architecture

```text
HTTP client
    │
    ▼
FastAPI routes / Pydantic schemas
    ├── Memory operations ── Services ── SQLAlchemy ── SQLite
    └── POST /chat ──────── ConversationService
                                ├── IntentAnalyzer / retrieval
                                ├── PromptBuilder
                                ├── LocalLLMClient ── Local LLM HTTP
                                └── ResponseComposer
```

The `app/` package contains `routes/`, `schemas/`, `models/`, `services/`, `core/`, `database.py` and `main.py`. Automated checks live under `tests/`.

## Quick start

Requires Python **3.14+**, as specified in `pyproject.toml`. Use [uv](https://docs.astral.sh/uv/):

```bash
git clone https://github.com/ilmuratore/python-developer-ai.git
cd python-developer-ai
uv sync
uv run uvicorn app.main:app --reload
```

The HTTP API is available at **http://127.0.0.1:8000** and interactive OpenAPI docs at **http://127.0.0.1:8000/docs**.

### Local model

Copy `.env.example` to `.env`, then adjust the local model identifier and HTTP address:

```dotenv
LOCAL_LLM_PROVIDER=lm_studio
LOCAL_LLM_BASE_URL=http://localhost:1234/v1
LOCAL_LLM_MODEL=your-local-model-id
LOCAL_LLM_TEMPERATURE=0.2
LOCAL_LLM_MAX_TOKENS=1200
LOCAL_LLM_TIMEOUT_SECONDS=60
```

Start the model server independently. `GET /health` checks SQLite connectivity, **not** the availability of an LLM.

```bash
curl http://127.0.0.1:8000/health
```

## Tests

```bash
uv run pytest
```

Some scenarios use a separate local model service and are identified as integration tests. Passing a unit suite does not demonstrate autonomous learning or model quality.

## Documentation and scope

- [Full technical reference](docs/TECHNICAL_REFERENCE.md): preserved API examples, schemas and local model instructions.
- [Project audit](PROJECT_AUDIT.md): implementation status, test coverage and limitations.
- [Local configuration](.env.example): supported environment variables.

This is a **personal experimental project**, not an authenticated multi-user SaaS service. Keep test datasets and any local model services on trusted machines.

## Author

[Simone Iengo](https://github.com/ilmuratore) · [Portfolio](https://ilmuratore.github.io/portfolio/) · [LinkedIn](https://www.linkedin.com/in/simone-iengo-557914109/)
