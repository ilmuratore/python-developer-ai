<div align="center">

![Python Developer AI — illustrazione editoriale](assets/portfolio-cover.svg)

# Python Developer AI

**Backend sperimentale per un assistente tecnico Python con memoria strutturata e modello linguistico locale.**

![Python](https://img.shields.io/badge/Python-3.14%2B-446C83?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-498E76?logo=fastapi&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Persistent_memory-92735A)
![Status](https://img.shields.io/badge/Stato-M02_stabilizzata-B18C62)

[**Case study nel portfolio**](https://ilmuratore.github.io/portfolio/projects/python-developer-ai/) · [**Riferimento tecnico**](docs/TECHNICAL_REFERENCE.md) · [**Audit**](PROJECT_AUDIT.md) · [**Roadmap**](ROADMAP.md)

</div>

## Panoramica

Python Developer AI esplora l'integrazione di un **backend FastAPI**, memoria persistente e un **LLM eseguito localmente**. Il sistema permette di registrare concetti, lezioni, correzioni, bug ed esempi di codice, recuperare la conoscenza utile e costruire una risposta contestualizzata.

Il progetto è un ambiente di sperimentazione per architetture AI e retrieval: **non è un agente autonomo in grado di apprendere senza supervisione**.

> [!NOTE]
> La copertina è un'illustrazione concettuale, non uno screenshot di un'applicazione. L'API non prevede una GUI web autonoma.

## Stato implementativo

| Milestone | Ambito | Stato documentato |
| --- | --- | --- |
| **M01** | Memory Core: modelli, API e memorie strutturate | Completata |
| **M02** | Chat single-turn, prompt builder, retrieval e LLM locale | Stabilizzata |
| **M03** | Memoria semantica e retrieval avanzato | **Da sviluppare** |

L'[audit tecnico](PROJECT_AUDIT.md) riporta 56 test passanti nella baseline M02 e uno smoke test LLM opzionale. Questo è un risultato **storico documentato**, non una nuova esecuzione dei test.

## Funzionalità

| Area | Comportamento attuale |
| --- | --- |
| **Memory Core** | CRUD di concetti e memorie attraverso endpoint strutturati |
| **Correzioni** | Registrazione esplicita di correzioni, incluse memorie tecniche |
| **Retrieval** | Recupero di conoscenza pertinente alla richiesta |
| **Chat locale** | Composizione del prompt e chiamata a LM Studio tramite API compatibile |
| **Strategie** | Modalità tutor, developer, debugger, reviewer, architect e altre |
| **Error handling** | Risposta tipizzata quando il server LLM non è disponibile |
| **Test** | Suite pytest e test di integrazione opzionali |

**Confine M02:** ogni richiesta `POST /chat` è **indipendente**. Non viene memorizzata automaticamente la cronologia, non esiste apprendimento implicito dalla conversazione e gli intenti `learn_concept` / `save_correction` non scrivono nel database.

## Architettura

```text
Client HTTP
    │
    ▼
FastAPI / routes
    │
    ▼
ConversationService
    ├── IntentAnalyzer
    ├── MemoryService ── SQLAlchemy ── SQLite
    ├── PromptBuilder
    ├── LocalLLMClient ── LM Studio (locale)
    └── ResponseComposer
```

```text
app/
├── core/           # Configurazione del modello e utilità
├── models/         # Entità persistenti
├── schemas/        # Contratti Pydantic
├── routes/         # Endpoint HTTP
├── services/       # Logica e orchestrazione
├── database.py     # Accesso SQLite / SQLAlchemy
└── main.py         # App FastAPI
tests/              # Verifiche unit e integrazione
docs/               # Documentazione tecnica
```

Per endpoint, schemi e payload dettagliati consulta il [riferimento tecnico M01–M02](docs/TECHNICAL_REFERENCE.md).

## Avvio rapido

**Prerequisiti:** Python **3.14 o superiore**, [uv](https://docs.astral.sh/uv/) e, solo per `/chat`, un server LLM locale compatibile con l'API OpenAI (es. LM Studio).

```bash
git clone https://github.com/ilmuratore/python-developer-ai.git
cd python-developer-ai
uv sync --group dev
```

Copia `.env.example` in `.env` e adatta `LOCAL_LLM_BASE_URL`, `LOCAL_LLM_MODEL` e gli altri parametri al tuo ambiente. Avvia il backend:

```bash
uv run uvicorn app.main:app --reload
```

La documentazione OpenAPI generata da FastAPI è normalmente disponibile in locale a `http://127.0.0.1:8000/docs`.

Esempio di richiesta `POST /chat`:

```json
{
  "message": "Spiegami le funzioni in Python",
  "mode": "tutor"
}
```

Se LM Studio non è avviato, la chat risponde con un errore controllato; le operazioni strutturate di memoria non richiedono un LLM online.

## Verifiche

```bash
uv run pytest
uv run ruff check .
uv run black --check .
```

I test che richiedono LM Studio sono **opzionali** e dipendono da servizi locali esterni. Non interpretare un test di API mockata come prova di qualità delle risposte del modello.

## Limiti e sicurezza

- Prototipo **locale e sperimentale**, non servizio multiutente pronto per Internet.
- Nessuna persistenza conversazionale implicita in M02.
- Nessun retrieval vettoriale M03 dichiarato come implementato.
- Database, endpoint e modello locale richiedono configurazione e controllo degli accessi adeguati prima di qualsiasi esposizione pubblica.

## Autore

[Simone Iengo](https://github.com/ilmuratore) · [Portfolio](https://ilmuratore.github.io/portfolio/)
