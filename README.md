# Python Developer AI Evolutivo

Backend sperimentale per un assistente AI evolutivo specializzato in Python.

Il progetto nasce con l'obiettivo di costruire un assistente tecnico educabile nel tempo, capace di salvare concetti, correzioni, esempi di codice, bug ricorrenti e di usare questa memoria per generare risposte progressivamente migliori.

Il sistema non è pensato come un semplice chatbot, ma come la base di un futuro developer artificiale specializzato, controllabile e incrementale.

---

## Stato del progetto

| Milestone | Nome | Stato |
|---|---|---|
| M01 | Memory Core MVP | Completata |
| M02 | Local AI Layer e Conversation Manager | Completata funzionalmente |
| M03 | Memoria Semantica e Retrieval Avanzato | Prossima milestone |

---

## Obiettivo generale

Il progetto vuole costruire un assistente AI capace di:

- ricevere insegnamenti manuali;
- salvare conoscenza persistente;
- recuperare memoria rilevante;
- usare correzioni ricevute dall'utente;
- distinguere conoscenza salvata da nuova proposta;
- rispondere usando un modello LLM locale;
- evolvere nel tempo attraverso memoria, correzioni ed esperienza.

---

## Stack tecnico

- Python
- FastAPI
- Pydantic
- SQLAlchemy
- SQLite
- pytest
- uv
- httpx
- LM Studio
- Modello LLM locale compatibile OpenAI API

---

## Struttura progetto

```text
python-developer-ai/
├── app/
│   ├── main.py
│   ├── database.py
│   │
│   ├── core/
│   │   └── llm_config.py
│   │
│   ├── models/
│   │   ├── concept.py
│   │   ├── lesson.py
│   │   ├── correction.py
│   │   ├── code_memory.py
│   │   └── bug_memory.py
│   │
│   ├── schemas/
│   │   ├── concept_schema.py
│   │   ├── lesson_schema.py
│   │   ├── correction_schema.py
│   │   ├── code_memory_schema.py
│   │   ├── bug_memory_schema.py
│   │   ├── ask_schema.py
│   │   └── chat_schema.py
│   │
│   ├── routes/
│   │   ├── concepts.py
│   │   ├── lessons.py
│   │   ├── corrections.py
│   │   ├── code_memory.py
│   │   ├── bug_memory.py
│   │   ├── memory.py
│   │   ├── ask.py
│   │   └── chat.py
│   │
│   └── services/
│       ├── concept_service.py
│       ├── lesson_service.py
│       ├── correction_service.py
│       ├── code_memory_service.py
│       ├── bug_memory_service.py
│       ├── memory_service.py
│       ├── ask_service.py
│       ├── local_llm_client.py
│       ├── prompt_builder.py
│       ├── intent_analyzer.py
│       ├── conversation_service.py
│       └── response_composer.py
│
├── tests/
├── pyproject.toml
├── uv.lock
├── .env.example
├── PROJECT_AUDIT.md
├── ROADMAP.md
└── README.md
```

---

# M01 — Memory Core MVP

## Obiettivo M01

La M01 costruisce il primo nucleo tecnico del progetto: un backend FastAPI con memoria persistente SQLite.

In questa fase il sistema non è ancora un assistente AI completo. L'obiettivo è dimostrare che può:

1. ricevere conoscenza;
2. salvarla;
3. recuperarla;
4. usarla in una risposta base;
5. salvare correzioni;
6. migliorare le risposte successive usando la memoria.

---

## Funzionalità M01

### Concepts

Gestione dei concetti Python.

Endpoint principali:

```http
POST /concepts
GET /concepts
GET /concepts/{id}
PUT /concepts/{id}
DELETE /concepts/{id}
```

Esempio concetto:

```json
{
  "name": "Funzione",
  "domain": "Python",
  "definition": "Una funzione è un blocco di codice riutilizzabile definito con def.",
  "difficulty": "base",
  "related_concepts": ["parametro", "return", "scope"],
  "examples": ["def saluta():\n    print('Ciao')"],
  "common_errors": ["Confondere print e return"],
  "teaching_notes": ["Prima spiegare def, nome funzione e indentazione."]
}
```

---

### Lessons

Gestione delle lezioni e delle spiegazioni collegate opzionalmente a un concetto.

Endpoint principali:

```http
POST /lessons
GET /lessons
GET /lessons/{id}
```

Esempio lezione:

```json
{
  "title": "Introduzione alle funzioni",
  "concept_id": 1,
  "content": "Una funzione è un blocco di codice riutilizzabile definito con def.",
  "level": "base"
}
```

---

### Corrections

Gestione delle correzioni fornite dall'utente.

Endpoint principali:

```http
POST /corrections
GET /corrections
GET /corrections/{id}
```

Esempio correzione:

```json
{
  "type": "didactic",
  "target": "Funzione",
  "original_response": "Una funzione serve a stampare un risultato.",
  "correction": "Una funzione non serve necessariamente a stampare. Può stampare, restituire un valore, fare entrambe le cose o nessuna delle due.",
  "rule_created": "Quando spieghi le funzioni a principianti, distinguere sempre print da return."
}
```

---

### Bug Memory

Memoria degli errori Python ricorrenti.

Endpoint principali:

```http
POST /bug-memory
GET /bug-memory
GET /bug-memory/{id}
```

---

### Code Memory

Memoria degli esempi di codice validati.

Endpoint principali:

```http
POST /code-memory
GET /code-memory
GET /code-memory/{id}
```

Esempio:

```json
{
  "language": "Python",
  "topic": "funzioni",
  "code": "def somma(a: int, b: int) -> int:\n    return a + b",
  "explanation": "Funzione che riceve due numeri interi e restituisce la loro somma.",
  "tests": ["assert somma(2, 3) == 5"],
  "validated": true
}
```

---

### Memory Search

Ricerca testuale nella memoria salvata.

Overview delle quantità salvate:

```http
GET /memory
```

Ricerca per testo:

```http
GET /memory/search?q=funzione
```

La ricerca può recuperare:

- concetti;
- lezioni;
- correzioni;
- bug memory;
- code memory.

---

### Ask Base

Endpoint base senza LLM reale.

```http
POST /ask
```

Esempio request:

```json
{
  "question": "Cos'è una funzione in Python?"
}
```

L'endpoint `/ask` recupera memoria rilevante e costruisce una risposta base.

---

## Stato di completamento M01

La M01 è completata rispetto al contratto della milestone:

- Concepts espone CRUD completo;
- Lessons, Corrections, Bug Memory e Code Memory espongono create/list/read;
- `/memory` mostra l'overview;
- `/memory/search` esegue ricerca testuale;
- `/ask` compone una risposta usando soltanto la memoria persistente;
- i flussi M01 sono coperti da test automatici.

Decisione sul lifecycle: update/delete generalizzati per tutti i tipi di memoria non fanno parte del contratto M01. Saranno definiti prima della M03, quando servirà sincronizzare ogni modifica con gli embedding.

---

# M02 — Local AI Layer e Conversation Manager

## Obiettivo M02

La M02 trasforma il backend M01 in un primo assistente conversazionale reale, collegato a un modello LLM locale eseguito sul PC dell'utente.

Questa milestone non usa API esterne a pagamento.

Il modello locale viene usato come motore linguistico, mentre la logica evolutiva rimane nel backend attraverso:

- memoria persistente;
- recupero della memoria;
- correzioni salvate;
- prompt dinamico;
- modalità operative;
- Conversation Manager.

---

## Architettura M02

```text
Utente
↓
POST /chat
↓
Chat Route
↓
ConversationService
↓
IntentAnalyzer
↓
MemoryService
↓
PromptBuilder
↓
LocalLLMClient
↓
LM Studio / LLM locale
↓
ResponseComposer
↓
Risposta finale
```

---

## Componenti M02

### LocalLLMClient

Comunica con il server LLM locale.

Responsabilità:

- inviare il prompt al modello locale;
- ricevere la risposta;
- estrarre il testo generato;
- gestire errori HTTP, timeout e server non disponibile.

---

### PromptBuilder

Costruisce il prompt dinamico per il modello.

Include:

- identità dell'assistente;
- modalità operativa;
- intento rilevato;
- memoria rilevante;
- correzioni salvate;
- esempi di codice validati;
- richiesta utente.

Regola fondamentale:

```text
Non fingere di ricordare informazioni non presenti nella memoria fornita.
Distingui tra memoria salvata, deduzione logica e nuova proposta.
```

---

### IntentAnalyzer

Riconosce l'intento della richiesta tramite regole testuali semplici.

Intenti iniziali:

- `learn_concept`
- `ask_question`
- `explain_code`
- `write_code`
- `debug_code`
- `generate_tests`
- `review_code`
- `save_correction`
- `unknown`

---

### ConversationService

Coordina tutto il flusso conversazionale.

Responsabilità:

1. ricevere il messaggio utente;
2. determinare modalità e intento;
3. recuperare memoria rilevante;
4. costruire il prompt;
5. chiamare il modello locale;
6. comporre la risposta finale;
7. restituire anche la memoria usata.

---

### ResponseComposer

Costruisce la risposta finale dell'API.

La risposta contiene:

- risposta generata;
- modalità usata;
- intento rilevato;
- memoria usata;
- informazioni sul modello locale;
- warning;
- eventuali errori controllati.

---

## Endpoint `/chat`

La M02 introduce il nuovo endpoint:

```http
POST /chat
```

Differenza tra `/ask` e `/chat`:

| Endpoint | Descrizione |
|---|---|
| `/ask` | risposta base usando memoria, senza LLM reale |
| `/chat` | risposta conversazionale usando memoria + LLM locale |

---

## Request `/chat`

```json
{
  "message": "Spiegami le funzioni in Python da principiante",
  "mode": "tutor"
}
```

Campi:

| Campo | Tipo | Obbligatorio | Descrizione |
|---|---|---|---|
| `message` | string | sì | messaggio dell'utente |
| `mode` | string | no | modalità operativa |

Modalità disponibili:

- `student`
- `tutor`
- `developer`
- `tester`
- `debugger`
- `reviewer`
- `architect`
- `auto`

---

## Response `/chat`

Esempio:

```json
{
  "answer": "Una funzione in Python è un blocco di codice riutilizzabile definito con def...",
  "mode": "tutor",
  "intent": "ask_question",
  "memory_used": {
    "concepts": [
      {
        "id": 1,
        "name": "Funzione",
        "domain": "Python",
        "definition": "Una funzione è un blocco di codice riutilizzabile definito con def.",
        "difficulty": "base"
      }
    ],
    "lessons": [],
    "corrections": [
      {
        "id": 1,
        "type": "didactic",
        "target": "Funzione",
        "correction": "Una funzione non serve necessariamente a stampare. Può stampare, restituire un valore, fare entrambe le cose o nessuna delle due.",
        "rule_created": "Quando spieghi le funzioni a principianti, distinguere sempre print da return."
      }
    ],
    "bug_memories": [],
    "code_memories": [
      {
        "id": 1,
        "language": "Python",
        "topic": "funzioni",
        "code": "def somma(a: int, b: int) -> int:\n    return a + b",
        "explanation": "Funzione che riceve due numeri interi e restituisce la loro somma.",
        "validated": true
      }
    ]
  },
  "llm": {
    "provider": "local",
    "engine": "lm_studio",
    "model": "qwen2.5-coder-7b-instruct"
  },
  "warnings": [],
  "error": null
}
```

---

## Gestione errori LLM locale

Se LM Studio non è avviato o non risponde, `/chat` restituisce un errore controllato.

Esempio:

```json
{
  "answer": null,
  "mode": "tutor",
  "intent": "ask_question",
  "memory_used": {
    "concepts": [],
    "lessons": [],
    "corrections": [],
    "bug_memories": [],
    "code_memories": []
  },
  "llm": {
    "provider": "local",
    "engine": "lm_studio",
    "model": "qwen2.5-coder-7b-instruct"
  },
  "warnings": [],
  "error": {
    "type": "local_llm_unavailable",
    "message": "Il server LLM locale non risponde. Verifica che LM Studio sia avviato."
  }
}
```

---

# Configurazione LM Studio

## 1. Installare LM Studio

Installare LM Studio sul PC.

## 2. Scaricare un modello locale

Modello consigliato per questa fase:

```text
Qwen2.5-Coder 7B Instruct GGUF
```

## 3. Avviare il server locale

In LM Studio avviare il server locale compatibile OpenAI API.

Configurazione consigliata:

```env
LOCAL_LLM_PROVIDER=lm_studio
LOCAL_LLM_BASE_URL=http://localhost:1234/v1
LOCAL_LLM_MODEL=qwen2.5-coder-7b-instruct
LOCAL_LLM_TEMPERATURE=0.2
LOCAL_LLM_MAX_TOKENS=1200
LOCAL_LLM_TIMEOUT_SECONDS=60
```

Se il backend gira dentro Docker, usare:

```env
LOCAL_LLM_BASE_URL=http://host.docker.internal:1234/v1
```

---

## Test manuale LM Studio

Verificare che il server locale risponda:

```bash
curl http://localhost:1234/v1/models
```

Test chat completion:

```bash
curl http://localhost:1234/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen2.5-coder-7b-instruct",
    "messages": [
      {
        "role": "user",
        "content": "Rispondi solo OK"
      }
    ],
    "temperature": 0.2
  }'
```

Su PowerShell:

```powershell
$body = @{
  model = "qwen2.5-coder-7b-instruct"
  messages = @(
    @{
      role = "user"
      content = "Rispondi solo OK"
    }
  )
  temperature = 0.2
} | ConvertTo-Json -Depth 5

Invoke-RestMethod `
  -Uri "http://localhost:1234/v1/chat/completions" `
  -Method Post `
  -ContentType "application/json" `
  -Body $body
```

---

# Installazione progetto

## 1. Clonare o aprire il progetto

```bash
cd python-developer-ai
```

## 2. Installare dipendenze

Con `uv`:

```bash
uv sync
```

Se serve aggiungere `httpx`:

```bash
uv add httpx
```

## 3. Avviare il backend

```bash
uv run uvicorn app.main:app --reload
```

Backend disponibile su:

```text
http://127.0.0.1:8000
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

---

# Health check

```http
GET /health
```

Risposta attesa:

```json
{
  "status": "ok",
  "project": "Python Developer AI Evolutivo",
  "milestone": "M01",
  "database": "connected"
}
```

---

# Test automatici

Eseguire:

```bash
uv run pytest -v
```

Risultato attuale validato:

```text
22 passed, 33 warnings
```

I test coprono:

- health check;
- CRUD concepts;
- create/list/read lessons;
- create/list/read corrections;
- create/list/read bug memory;
- create/list/read code memory;
- memory overview;
- memory search;
- ask service;
- chat endpoint;
- ConversationService;
- IntentAnalyzer;
- PromptBuilder;
- LocalLLMClient;
- gestione errore LLM locale.

I test M02 usano mock e non richiedono LM Studio acceso.

---

# Warning attuali

I warning presenti non bloccano il progetto.

## FastAPI `on_event` deprecato

```text
on_event is deprecated, use lifespan event handlers instead.
```

Da sistemare in una fase futura migrando a `lifespan`.

## Starlette TestClient / httpx

```text
Using httpx with starlette.testclient is deprecated; install httpx2 instead.
```

Non blocca i test.

## `datetime.utcnow()` deprecato

```text
datetime.datetime.utcnow() is deprecated
```

In futuro sostituire:

```python
datetime.utcnow
```

con:

```python
from datetime import UTC, datetime

datetime.now(UTC)
```

---

# Esempio flusso reale M02

## 1. Salvare un concetto

```json
{
  "name": "Funzione",
  "domain": "Python",
  "definition": "Una funzione è un blocco di codice riutilizzabile definito con def.",
  "difficulty": "base"
}
```

## 2. Salvare una correzione

```json
{
  "type": "didactic",
  "target": "Funzione",
  "original_response": "Una funzione serve a stampare.",
  "correction": "Una funzione non serve necessariamente a stampare. Può stampare, restituire un valore, fare entrambe le cose o nessuna delle due.",
  "rule_created": "Quando spieghi le funzioni a principianti, distinguere sempre print da return."
}
```

## 3. Salvare code memory

```json
{
  "language": "Python",
  "topic": "funzioni",
  "code": "def somma(a: int, b: int) -> int:\n    return a + b",
  "explanation": "Funzione che riceve due numeri interi e restituisce la loro somma.",
  "tests": ["assert somma(2, 3) == 5"],
  "validated": true
}
```

## 4. Chiamare `/chat`

```json
{
  "message": "Spiegami le funzioni in Python da principiante",
  "mode": "tutor"
}
```

Il sistema deve:

1. recuperare il concetto `Funzione`;
2. recuperare la correzione su `print` e `return`;
3. recuperare l'esempio `somma`;
4. costruire il prompt;
5. inviare il prompt al modello locale;
6. restituire risposta e memoria usata.

---

# Criteri di completamento M02

La M02 è considerata completata funzionalmente quando:

- LM Studio è installato;
- un modello locale è scaricato;
- il server locale risponde;
- il backend legge la configurazione LLM;
- `LocalLLMClient` comunica con il server locale;
- `PromptBuilder` genera prompt corretti;
- `IntentAnalyzer` riconosce intenti base;
- `ConversationService` coordina memoria e modello;
- endpoint `POST /chat` funziona;
- `/chat` usa memoria reale della M01;
- la risposta mostra la memoria usata;
- il sistema gestisce server LLM non disponibile;
- i test automatici passano.

Stato attuale:

```text
M02 — Local AI Layer e Conversation Manager
STATO: COMPLETATA FUNZIONALMENTE
```

---

# Roadmap prossima

## M03 — Memoria Semantica e Retrieval Avanzato

Obiettivo della prossima milestone:

- introdurre embeddings locali;
- migliorare la ricerca nella memoria;
- passare da ricerca testuale semplice a ricerca semantica;
- recuperare concetti simili;
- classificare meglio conoscenze e correzioni;
- preparare la base per un knowledge graph futuro.

---

# Comandi utili

Avvio backend:

```bash
uv run uvicorn app.main:app --reload
```

Esecuzione test:

```bash
uv run pytest -v
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

Verifica LM Studio:

```bash
curl http://localhost:1234/v1/models
```

Commit consigliato:

```bash
git add .
git commit -m "Complete M02 local AI layer and conversation manager"
git tag m02-local-ai-layer
```

---

# Nota progettuale

La M02 non rende ancora il sistema un developer autonomo.

Porta però il progetto da:

```text
memoria persistente
```

a:

```text
memoria persistente
+
modello LLM locale
+
conversation manager
```

Questo è il primo nucleo reale del Python Developer AI Evolutivo come assistente conversazionale locale.
