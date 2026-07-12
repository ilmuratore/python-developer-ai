> **Documento storico.** Conservato per contesto e visione originaria. Non sostituisce i contratti stabilizzati nel codice, nel README o nella specifica normativa M03.

# Documento Milestone 02

## Progetto: Python Developer AI Evolutivo

## M02 — Local AI Layer e Conversation Manager

## 1. Obiettivo della Milestone 02

La Milestone 02 ha lo scopo di trasformare il backend creato nella M01 in un primo assistente conversazionale reale, collegato a un modello linguistico locale eseguito sul PC dell’utente.

La M01 ha costruito il nucleo della memoria:

- concetti Python;

- lezioni;

- correzioni;

- bug memory;

- code memory;

- ricerca base nella memoria;

- endpoint /ask.

La M02 aggiunge il primo vero livello AI conversazionale.

In questa milestone non verrà usata una API esterna a pagamento come ChatGPT, Claude o altri servizi cloud.

La scelta tecnica della M02 è usare un modello LLM locale, eseguito sul computer dell’utente.

Nome tecnico della milestone:

```text
M02 — Local AI Layer e Conversation Manager
```

## 2. Cambio di direzione rispetto alla previsione iniziale

Nel documento M01 la M02 era stata prevista come:

```text
M02 — AI Layer e Conversation Manager
```

con possibile collegamento a un LLM via API.

Tuttavia, per evitare costi ricorrenti legati ai token, la M02 viene ridefinita come:

```text
M02 — Local AI Layer e Conversation Manager
```

Quindi il sistema non chiamerà un provider esterno, ma un server locale installato sul PC.

La logica sarà:

```text
Backend FastAPI
    ↓
LocalLLMClient
    ↓
Server LLM locale
    ↓
Modello AI locale
```

## 3. Principio guida della M02

Il modello LLM locale non rappresenta da solo l’intera intelligenza del progetto.

Il modello locale è solo il motore linguistico.

La vera logica evolutiva nasce dall’unione di:

```text
memoria persistente
+ recupero della memoria
+ correzioni salvate
+ prompt costruito dinamicamente
+ modalità operative
+ regole comportamentali
+ aggiornamento progressivo della conoscenza
```

Il modello locale deve ricevere il contesto recuperato dalla memoria della M01 e rispondere rispettando ciò che il sistema conosce realmente.

## 4. Risultato atteso della M02

Alla fine della Milestone 02 il sistema dovrà essere in grado di:

- ricevere un messaggio utente tramite un nuovo endpoint /chat;

- riconoscere una modalità operativa base;

- recuperare memoria rilevante dalla M01;

- costruire un prompt per il modello locale;

- inviare il prompt al motore LLM locale;

- ricevere una risposta generata dal modello;

- restituire risposta e memoria utilizzata;

- distinguere tra conoscenza salvata e nuova proposta;

- gestire errori del modello locale;

- testare il flusso con mock del client LLM.

## 5. Cosa NON fare nella M02

La M02 non deve ancora implementare tutto il progetto.

Sono esclusi:

- training di un modello AI da zero;

- fine-tuning;

- frontend React;

- knowledge graph avanzato;

- embeddings semantici;

- ChromaDB;

- Qdrant;

- Neo4j;

- sandbox di esecuzione codice;

- lettura automatica di repository;

- generazione autonoma di interi progetti;

- multi-assistente;

- deploy cloud;

- memoria vettoriale avanzata;

- strumenti agentici complessi.

La M02 deve concentrarsi su una cosa precisa:

```text
collegare memoria M01 + modello locale + conversation manager
```

## 6. Stack tecnico M02

### Backend

Python
FastAPI
Pydantic
SQLAlchemy
SQLite

### Motore AI locale consigliato

LM Studio

### Alternativa possibile

Ollama

### Modello iniziale consigliato

Qwen2.5-Coder 7B Instruct GGUF quantizzato

### Testing

pytest

### HTTP client

httpx oppure requests

### Configurazione

file .env oppure core/config.py

## 7. Architettura logica M02

Schema generale:

```text
Utente
  ↓
POST /chat
  ↓
Chat Route
  ↓
Conversation Service
  ↓
Intent Analyzer base
  ↓
Memory Retriever
  ↓
Prompt Builder
  ↓
Local LLM Client
  ↓
LLM locale
  ↓
Response Composer
  ↓
Risposta finale
```

La M02 non sostituisce la M01.

La M02 usa la M01 come base.

## 8. Nuova struttura progetto

La struttura della M01 viene estesa così:

```text
python-developer-ai/
│
├── app/
│   ├── main.py
│   ├── database.py
│   │
│   ├── core/
│   │   ├── config.py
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
│   ├── services/
│   │   ├── concept_service.py
│   │   ├── correction_service.py
│   │   ├── memory_service.py
│   │   ├── ask_service.py
│   │   ├── local_llm_client.py
│   │   ├── prompt_builder.py
│   │   ├── conversation_service.py
│   │   ├── intent_analyzer.py
│   │   └── response_composer.py
│
├── tests/
│   ├── test_chat.py
│   ├── test_prompt_builder.py
│   ├── test_local_llm_client.py
│   └── test_conversation_service.py
│
├── pyproject.toml
├── uv.lock
├── README.md
└── .env.example
```

## 9. Componenti principali della M02

### 9.1 LocalLLMClient

Il LocalLLMClient è il componente che comunica con il motore LLM locale.

Non deve conoscere la logica della memoria.

Non deve sapere nulla di concetti, correzioni o bug.

Il suo unico compito è:

- ricevere un prompt;

- inviarlo al server locale;

- ricevere la risposta;

- restituire il testo generato.

Esempio di responsabilità:

```text
Prompt in input
    ↓
HTTP request a LM Studio
    ↓
Risposta modello
    ↓
Testo finale
```

Configurazione prevista:

```text
LOCAL_LLM_BASE_URL=http://localhost:1234/v1
LOCAL_LLM_MODEL=qwen2.5-coder-7b-instruct
LOCAL_LLM_TEMPERATURE=0.2
LOCAL_LLM_MAX_TOKENS=1200
```

### 9.2 PromptBuilder

Il PromptBuilder costruisce il prompt da inviare al modello locale.

Deve ricevere:

- messaggio utente;

- modalità operativa;

- memoria rilevante;

- regole generali dell’assistente;

- eventuali correzioni salvate;

- eventuali bug memory collegati;

- eventuali esempi di codice validati.

Il prompt deve contenere una regola fondamentale:

```text
Non fingere di ricordare informazioni non presenti nella memoria fornita.
Distingui sempre tra:
- memoria salvata;
- deduzione logica;
- nuova proposta.
```

### 9.3 ConversationService

Il ConversationService coordina tutto il flusso.

Responsabilità:

- ricevere il messaggio;

- determinare la modalità operativa;

- chiamare il Memory Retriever;

- chiamare il Prompt Builder;

- chiamare il Local LLM Client;

- comporre la risposta finale;

- restituire anche la memoria usata.

È il cervello operativo della M02.

### 9.4 IntentAnalyzer base

Nella M02 l’Intent Analyzer deve essere semplice.

Non serve ancora un classificatore avanzato.

Può riconoscere intenti tramite regole testuali.

Intenti iniziali:

```text
learn_concept
ask_question
explain_code
write_code
debug_code
generate_tests
review_code
save_correction
unknown
```

Esempi:

```text
"Spiegami le liste" → ask_question
"Crea una funzione" → write_code
"Questo errore cosa significa?" → debug_code
"Scrivi i test" → generate_tests
"Rivedi questo codice" → review_code
```

### 9.5 ResponseComposer

Il ResponseComposer costruisce la risposta finale dell’API.

Deve restituire:

- risposta generata;

- modalità usata;

- intento rilevato;

- memoria usata;

- provider LLM;

- eventuali warning;

- eventuali errori controllati.

Esempio:

```text
{
  "answer": "Una funzione in Python è...",
  "mode": "tutor",
  "intent": "ask_question",
  "memory_used": {
    "concepts": ["Funzione"],
    "corrections": ["Distinguere print e return"],
    "bugs": []
  },
  "llm_provider": "local_lm_studio"
}
```

## 10. Nuovo endpoint /chat

La M02 introduce un nuovo endpoint:

```text
POST /chat
```

Questo endpoint non elimina /ask.

Differenza:

```text
/ask  → risposta base usando memoria, senza LLM reale
/chat → risposta conversazionale usando memoria + LLM locale
```

## 11. Schema request /chat

Esempio:

```text
{
  "message": "Spiegami le funzioni in Python da principiante",
  "mode": "tutor"
}
```

Campi:

```text
message: stringa obbligatoria
mode: modalità opzionale
```

Modalità iniziali:

```text
student
tutor
developer
tester
debugger
reviewer
architect
auto
```

Se la modalità non viene specificata, il sistema usa:

```text
auto
```

## 12. Schema response /chat

Esempio:

```text
{
  "answer": "Una funzione in Python è un blocco di codice riutilizzabile definito con def...",
  "mode": "tutor",
  "intent": "ask_question",
  "memory_used": {
    "concepts": ["Funzione"],
    "lessons": ["Introduzione alle funzioni"],
    "corrections": ["Nelle spiegazioni base distinguere print e return"],
    "bug_memories": [],
    "code_memories": []
  },
  "llm": {
    "provider": "local",
    "engine": "lm_studio",
    "model": "qwen2.5-coder-7b-instruct"
  }
}
```

## 13. Modalità operative M02

La M02 deve iniziare a supportare le modalità definite nel paper.

### Modalità Student

Serve quando l’utente vuole insegnare qualcosa all’assistente.

Esempio:

```text
Ricorda che nei progetti didattici FastAPI preferisco partire senza SQLAlchemy.
```

Nella M02 questa modalità può solo preparare il testo per una futura memoria.

Il salvataggio automatico avanzato arriverà dopo.

### Modalità Tutor

Serve per spiegare concetti.

Esempio:

```text
Spiegami le funzioni in Python.
```

Il sistema deve:

- recuperare concetti;

- recuperare lezioni;

- recuperare correzioni didattiche;

- rispondere in modo chiaro.

### Modalità Developer

Serve per generare codice.

Esempio:

```text
Crea una funzione Python che valida una email.
```

Il sistema deve:

- recuperare preferenze salvate;

- usare type hints se coerente;

- proporre codice leggibile;

- segnalare edge case;

- suggerire test.

Nella M02 la generazione codice è ancora assistita dal modello, non ancora verificata da sandbox.

### Modalità Tester

Serve per proporre test.

Esempio:

```text
Scrivi test pytest per questa funzione.
```

Il sistema deve:

- proporre casi normali;

- proporre edge case;

- proporre input errati;

- considerare bug memory se rilevante.

### Modalità Debugger

Serve per analizzare errori.

Esempio:

```text
Questo errore cosa significa? TypeError: unsupported operand type(s)
```

Il sistema deve:

- cercare bug memory;

- spiegare causa probabile;

- proporre correzione;

- proporre test di regressione.

### Modalità Reviewer

Serve per revisionare codice.

Esempio:

```text
Questo codice è scritto bene?
```

Il sistema deve controllare:

- leggibilità;

- naming;

- duplicazione;

- sicurezza;

- testabilità;

- separazione responsabilità.

### Modalità Architect

Serve per progettare strutture.

Esempio:

```text
Organizza una piccola API FastAPI per task.
```

Il sistema deve proporre:

- struttura cartelle;

- responsabilità dei moduli;

- endpoint;

- modelli;

- servizi;

- test.

## 14. Prompt base M02

Il prompt dovrà essere costruito dinamicamente.

Struttura consigliata:

```text
Sei Python Developer AI Evolutivo.

Identità:
Sei un developer artificiale specializzato in Python, educabile nel tempo, capace di usare memoria persistente, correzioni e preferenze dell’utente.

Regole:
1. Usa la memoria fornita.
2. Non inventare memoria.
3. Distingui tra memoria salvata, deduzione e nuova proposta.
4. Se la richiesta è ambigua, fai domande.
5. Se l’utente propone qualcosa di tecnicamente errato, correggilo.
6. Produci codice leggibile.
7. Quando produci codice significativo, suggerisci test.
8. Considera edge case.
9. Rispetta la modalità operativa richiesta.

Modalità corrente:
{mode}

Intento rilevato:
{intent}

Memoria rilevante:
{memory_context}

Richiesta utente:
{user_message}

Rispondi in italiano, in modo tecnico, chiaro e diretto.
```

## 15. Memory Context

Il Memory Context è il blocco che contiene i dati recuperati dalla M01.

Esempio:

```text
CONCETTI TROVATI:
- Funzione: blocco di codice riutilizzabile definito con def.
- Return: istruzione che restituisce un valore al chiamante.

CORREZIONI TROVATE:
- Quando spieghi funzioni a principianti, distingui sempre print e return.

BUG MEMORY TROVATI:
- TypeError: operazione tra tipi incompatibili.

CODE MEMORY TROVATI:
- def somma(a: int, b: int) -> int: return a + b
```

Il modello locale non deve accedere direttamente al database.

Il database viene letto dal backend.

Il modello riceve solo il contesto già selezionato.

## 16. Gestione errori M02

La M02 deve gestire errori controllati.

Possibili errori:

```text
LLM locale non avviato
Timeout del modello
Risposta vuota
Errore HTTP
Modello troppo lento
Prompt troppo lungo
Memoria non trovata
```

Esempio risposta errore:

```text
{
  "answer": null,
  "error": {
    "type": "local_llm_unavailable",
    "message": "Il server LLM locale non risponde. Verifica che LM Studio sia avviato."
  }
}
```

## 17. Configurazione LM Studio

La M02 prevede l’uso iniziale di LM Studio.

Passaggi manuali:

```text
1. Installare LM Studio.
2. Scaricare un modello GGUF compatibile.
3. Selezionare un modello coding leggero.
4. Avviare il server locale.
5. Verificare endpoint locale.
6. Collegare FastAPI al server locale.
```

Configurazione consigliata:

```text
Base URL: http://localhost:1234/v1
Model: Qwen2.5-Coder 7B Instruct GGUF
Temperature: 0.2
Max tokens: 1200
```

## 18. File .env.example

La M02 deve introdurre un file .env.example:

```text
LOCAL_LLM_PROVIDER=lm_studio
LOCAL_LLM_BASE_URL=http://localhost:1234/v1
LOCAL_LLM_MODEL=qwen2.5-coder-7b-instruct
LOCAL_LLM_TEMPERATURE=0.2
LOCAL_LLM_MAX_TOKENS=1200
LOCAL_LLM_TIMEOUT_SECONDS=60
```

## 19. Task tecnici della M02

### Fase M02.1 — Preparazione motore locale

Obiettivi:

- installare LM Studio;

- scaricare modello locale;

- avviare server locale;

- verificare che risponda.

Deliverable:

- LM Studio installato;

- modello scaricato;

- server locale attivo;

- test manuale completato.

### Fase M02.2 — Configurazione progetto

Obiettivi:

- aggiungere variabili ambiente;

- creare llm_config.py;

- aggiornare `pyproject.toml` e `uv.lock`;

- aggiungere httpx o requests.

Deliverable:

- configurazione LLM locale leggibile dal backend.

### Fase M02.3 — LocalLLMClient

Obiettivi:

- creare client HTTP verso server locale;

- inviare prompt;

- ricevere risposta;

- gestire errori;

- gestire timeout.

Deliverable:

- local_llm_client.py;

- test con mock;

- test manuale con server locale.

### Fase M02.4 — PromptBuilder

Obiettivi:

- costruire prompt dinamico;

- includere modalità;

- includere intento;

- includere memoria;

- includere regole comportamentali.

Deliverable:

- prompt_builder.py;

- test del prompt generato.

### Fase M02.5 — IntentAnalyzer base

Obiettivi:

- riconoscere intenti semplici;

- usare parole chiave;

- restituire intent coerente.

Deliverable:

- intent_analyzer.py;

- test sugli intenti principali.

### Fase M02.6 — ConversationService

Obiettivi:

- orchestrare tutto il flusso;

- recuperare memoria;

- costruire prompt;

- chiamare LLM locale;

- comporre risposta.

Deliverable:

- conversation_service.py;

- test con LocalLLMClient mockato.

### Fase M02.7 — Endpoint /chat

Obiettivi:

- creare route /chat;

- validare request;

- restituire response completa;

- integrare ConversationService.

Deliverable:

- endpoint POST /chat funzionante.

### Fase M02.8 — Integrazione memoria M01

Obiettivi:

- usare memory_service;

- recuperare concetti rilevanti;

- recuperare correzioni rilevanti;

- recuperare bug memory;

- recuperare code memory.

Deliverable:

- /chat risponde usando memoria reale.

### Fase M02.9 — Gestione errori LLM

Obiettivi:

- gestire server locale spento;

- gestire timeout;

- gestire risposta non valida;

- restituire messaggi chiari.

Deliverable:

- error handling robusto.

### Fase M02.10 — Test automatici

Obiettivi:

- test PromptBuilder;

- test IntentAnalyzer;

- test ConversationService;

- test /chat;

- test errore LLM non disponibile.

Deliverable:

- pytest funzionante;

- test senza bisogno del modello reale.

## 20. Test previsti

Test minimi:

```text
test_prompt_builder_contains_user_message
test_prompt_builder_contains_memory
test_intent_analyzer_detects_write_code
test_intent_analyzer_detects_debug_code
test_conversation_service_uses_memory
test_chat_endpoint_returns_answer
test_chat_endpoint_handles_llm_error
```

Il modello locale non deve essere obbligatorio nei test automatici.

Nei test si userà un mock.

## 21. Esempio flusso completo M02

### Input utente

```text
{
  "message": "Spiegami le funzioni in Python da principiante",
  "mode": "tutor"
}
```

### Memoria trovata

```text
Concept:
Funzione — blocco di codice riutilizzabile definito con def.

Correction:
Nelle spiegazioni base sulle funzioni, distinguere sempre print e return.

Common error:
Confondere print e return.
```

### Prompt generato

```text
Sei Python Developer AI Evolutivo.

Modalità corrente: tutor
Intento rilevato: ask_question

Memoria rilevante:
- Funzione: blocco di codice riutilizzabile definito con def.
- Correzione: distinguere sempre print e return.
- Errore comune: confondere print e return.

Richiesta utente:
Spiegami le funzioni in Python da principiante.

Rispondi in modo chiaro, diretto e adatto a un principiante.
```

### Risposta attesa

```text
{
  "answer": "Una funzione in Python è un blocco di codice riutilizzabile definito con def...",
  "mode": "tutor",
  "intent": "ask_question",
  "memory_used": {
    "concepts": ["Funzione"],
    "corrections": ["Distinguere print e return"],
    "bug_memories": [],
    "code_memories": []
  }
}
```

## 22. Criteri di completamento della M02

La M02 può essere considerata completata quando:

- LM Studio è installato;

- un modello locale è scaricato;

- il server locale risponde;

- il backend FastAPI legge la configurazione LLM;

- LocalLLMClient comunica con il server locale;

- PromptBuilder genera prompt corretti;

- IntentAnalyzer riconosce intenti base;

- ConversationService coordina memoria e modello;

- endpoint POST /chat funziona;

- /chat usa la memoria della M01;

- la risposta indica la memoria usata;

- il sistema gestisce server LLM non disponibile;

- i test automatici passano;

- il README viene aggiornato con istruzioni M02.

## 23. Output finale della M02

Al termine della M02 il progetto dovrà avere:

```text
python-developer-ai/
├── backend FastAPI M01 funzionante
├── memoria persistente SQLite
├── endpoint /ask base
├── endpoint /chat con LLM locale
├── LocalLLMClient
├── PromptBuilder
├── IntentAnalyzer base
├── ConversationService
├── ResponseComposer
├── configurazione LM Studio
├── test automatici
└── README aggiornato
```

## 24. Livello di autonomia raggiunto dalla M02

La M02 porta il sistema da:

```text
Livello 2 — Memoria persistente
```

verso:

```text
Livello 3 — Tutor tecnico
```

con un primo ingresso nel:

```text
Livello 4 — Developer assistito
```

Non siamo ancora al developer autonomo.

Ma da questa milestone l’assistente inizia a rispondere in modo conversazionale usando:

- memoria;

- correzioni;

- esempi;

- bug memory;

- modello locale.

## 25. Regola strategica della M02

La M02 non deve cercare di creare subito un agente autonomo.

Deve creare un ponte stabile tra:

```text
memoria salvata
+
modello linguistico locale
+
conversation manager
```

Il successo della M02 non si misura dalla grandezza del modello usato.

Si misura da quanto bene il sistema riesce a:

- recuperare memoria;

- inserirla nel prompt;

- farla rispettare al modello;

- distinguere ciò che sa da ciò che propone;

- rispondere senza dipendere da servizi a pagamento.

## 26. Nome tecnico finale

Nome consigliato:

```text
M02 — Local AI Layer e Conversation Manager
```

Descrizione:

```text
Integrazione di un modello linguistico locale nel backend del Python Developer AI Evolutivo, con Conversation Manager, Prompt Builder, recupero della memoria M01 e nuovo endpoint conversazionale /chat.
```

## 27. Prossima milestone prevista

Dopo la M02, la milestone successiva sarà:

```text
M03 — Memoria Semantica e Retrieval Avanzato
```

Obiettivo M03:

- introdurre embeddings locali;

- migliorare la ricerca nella memoria;

- passare da ricerca testuale semplice a ricerca semantica;

- recuperare concetti simili;

- classificare meglio conoscenze e correzioni;

- preparare la base per un knowledge graph futuro.

## 28. Formula finale della M02

La M02 rappresenta il primo momento in cui il Python Developer AI Evolutivo smette di essere solo un backend di memoria e diventa un assistente conversazionale locale.

Non usa token a pagamento.

Non dipende da provider esterni.

Non addestra un modello da zero.

Usa un modello locale come motore linguistico, ma mantiene la propria identità evolutiva attraverso memoria, correzioni e regole salvate.

La direzione della M02 è:

```text
memoria M01
    +
modello locale
    +
conversation manager
    =
primo assistente AI evolutivo conversazionale
```
