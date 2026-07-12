# Patch M02 — Local AI Layer e Conversation Manager

> Documento storico archiviato il 12 luglio 2026. Le istruzioni seguenti
> descrivono la patch originaria e non sono più normative. Per installazione,
> configurazione e uso corrente fare riferimento al `README.md` nella root.

Questa patch aggiunge al backend M01:

- configurazione LLM locale;
- `LocalLLMClient` per LM Studio compatibile OpenAI API;
- `PromptBuilder`;
- `IntentAnalyzer` base;
- `ConversationService`;
- `ResponseComposer`;
- schema `ChatRequest` / `ChatResponse`;
- endpoint `POST /chat`;
- test automatici con mock, senza obbligo di avviare il modello reale.

## File da copiare

Copia le cartelle `app/` e `tests/` dentro la root del progetto `python-developer-ai`.

Aggiungi in `requirements.txt`:

```txt
httpx
```

Aggiungi in `app/main.py`:

```python
from app.routes import chat

app.include_router(chat.router)
```

## Avvio LM Studio

Configurazione consigliata:

```env
LOCAL_LLM_PROVIDER=lm_studio
LOCAL_LLM_BASE_URL=http://localhost:1234/v1
LOCAL_LLM_MODEL=qwen2.5-coder-7b-instruct
LOCAL_LLM_TEMPERATURE=0.2
LOCAL_LLM_MAX_TOKENS=1200
LOCAL_LLM_TIMEOUT_SECONDS=60
```

LM Studio deve avere il server locale attivo sulla porta `1234`.

## Test

```bash
uv run pytest -v
```

I test M02 usano mock e non richiedono il modello locale acceso.

## Test manuale endpoint

```json
POST /chat
{
  "message": "Spiegami le funzioni in Python da principiante",
  "mode": "tutor"
}
```
