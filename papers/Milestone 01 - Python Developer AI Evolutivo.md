> **Documento storico.** Conservato per contesto e visione originaria. Non sostituisce i contratti stabilizzati nel codice, nel README o nella specifica normativa M03.

# Documento Milestone 01

## Progetto: Python Developer AI Evolutivo

## M01 — Fondazione tecnica e primo MVP di memoria

## 1. Obiettivo della Milestone 01

La Milestone 01 ha lo scopo di trasformare il paper fondativo del progetto in una prima base tecnica reale.

In questa fase non costruiremo ancora un’intelligenza artificiale completa, autonoma o capace di programmare da sola progetti complessi.

L’obiettivo concreto è creare il primo nucleo del sistema:

- un backend Python;

- una memoria persistente;

- una struttura dati per concetti, correzioni, esempi ed errori;

- API iniziali;

- un primo ciclo operativo dell’assistente;

- una base pronta per collegare successivamente un modello AI via API.

La M01 serve quindi a costruire lo scheletro del futuro Python Developer AI Evolutivo.

## 2. Principio guida della M01

Il progetto nasce dall’idea di creare un assistente educabile nel tempo.

Per questo la prima milestone non deve partire dalla generazione avanzata di codice, ma dalla memoria.

La memoria è il cuore del sistema.

Prima ancora di avere un assistente molto intelligente, dobbiamo costruire un sistema capace di:

- ricevere conoscenza;

- salvarla;

- recuperarla;

- aggiornarla;

- correggerla;

- usarla nelle risposte successive.

La M01 deve dimostrare questo ciclo fondamentale:

```text
insegnamento → salvataggio → domanda → recupero memoria → risposta → correzione → memoria aggiornata
```

## 3. Risultato atteso della M01

Alla fine della Milestone 01 dovremo avere un backend funzionante che permette di:

- creare concetti Python;

- leggere concetti salvati;

- salvare lezioni/spiegazioni;

- salvare esempi di codice;

- salvare correzioni dell’utente;

- salvare errori Python comuni;

- interrogare la memoria;

- simulare una prima risposta dell’assistente usando la memoria disponibile.

Non serve ancora avere una UI avanzata.

La M01 può essere testata tramite:

- Swagger UI di FastAPI;

- Postman;

- script Python;

- curl;

- test automatici.

## 4. Cosa NON fare nella M01

Nella M01 non dobbiamo disperderci.

Sono esclusi:

- training di un modello AI da zero;

- fine-tuning;

- modello locale;

- knowledge graph avanzato;

- frontend React completo;

- sandbox di esecuzione codice;

- lettura automatica di repository;

- multi-assistente;

- autonomia completa;

- generazione complessa di software;

- integrazione Git;

- deploy cloud.

Queste parti arriveranno dopo.

La M01 deve essere piccola, concreta, funzionante e testabile.

## 5. Stack tecnico M01

### Linguaggio

Python

### Backend

FastAPI

### Validazione dati

Pydantic

### Database

SQLite

### ORM

SQLAlchemy

### Migrazioni

Non obbligatorie nella M01.

Alembic può essere introdotto dalla M02 o M03.

### Testing

pytest

### Qualità codice

ruff
black

### Ambiente virtuale

venv oppure uv

Per semplicità iniziale si può usare venv.

## 6. Struttura progetto proposta

```text
python-developer-ai/
│
├── app/
│   ├── main.py
│   ├── database.py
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
│   │   └── bug_memory_schema.py
│   │
│   ├── routes/
│   │   ├── concepts.py
│   │   ├── lessons.py
│   │   ├── corrections.py
│   │   ├── code_memory.py
│   │   ├── bug_memory.py
│   │   ├── memory.py
│   │   └── ask.py
│   │
│   ├── services/
│   │   ├── concept_service.py
│   │   ├── correction_service.py
│   │   ├── memory_service.py
│   │   └── ask_service.py
│   │
│   └── core/
│       └── config.py
│
├── tests/
│   ├── test_concepts.py
│   ├── test_corrections.py
│   ├── test_memory.py
│   └── test_ask.py
│
├── pyproject.toml
├── uv.lock
├── README.md
└── .gitignore
```

## 7. Moduli della M01

### 7.1 Modulo Concepts

Serve a salvare i concetti Python.

Esempi:

- variabile;

- funzione;

- lista;

- tupla;

- dizionario;

- classe;

- oggetto;

- modulo;

- eccezione.

Ogni concetto deve contenere:

- nome;

- dominio;

- definizione;

- livello di difficoltà;

- concetti collegati;

- esempi;

- errori comuni;

- note didattiche.

Esempio logico:

```text
{
  "name": "Lista",
  "domain": "Python",
  "definition": "Struttura dati ordinata, mutabile e indicizzata.",
  "difficulty": "base",
  "related_concepts": ["indice", "ciclo for", "append", "len"],
  "examples": ["numeri = [1, 2, 3]", "numeri.append(4)"],
  "common_errors": ["Confondere lista e tupla", "Accedere a un indice inesistente"],
  "teaching_notes": ["Per principianti spiegare prima indice, len, append e ciclo for."]
}
```

### 7.2 Modulo Lessons

Serve a salvare spiegazioni insegnate dall’utente o validate dall’assistente.

Una lezione può essere collegata a un concetto.

Esempio:

```text
{
  "title": "Introduzione alle funzioni",
  "concept_id": 1,
  "content": "Una funzione è un blocco di codice riutilizzabile definito con def.",
  "level": "base"
}
```

### 7.3 Modulo Corrections

Questo è uno dei moduli più importanti.

Ogni correzione dell’utente deve poter diventare memoria.

Esempio:

```text
{
  "type": "didactic",
  "target": "python_list",
  "original_response": "Le liste si spiegano partendo dalle list comprehension.",
  "correction": "Per principianti bisogna prima spiegare indice, append, len, remove e ciclo for.",
  "rule_created": "Quando spieghi le liste a principianti, non partire dalle list comprehension."
}
```

Tipi di correzione previsti:

- conceptual;

- technical;

- code;

- didactic;

- architectural;

- style;

- security;

- performance.

### 7.4 Modulo Code Memory

Serve a salvare esempi di codice Python validati.

Esempio:

```text
{
  "language": "Python",
  "topic": "funzioni",
  "code": "def somma(a: int, b: int) -> int:\n    return a + b",
  "explanation": "Funzione che restituisce la somma di due numeri interi.",
  "tests": ["assert somma(2, 3) == 5"],
  "validated": true
}
```

### 7.5 Modulo Bug Memory

Serve a salvare errori Python ricorrenti.

Esempio:

```text
{
  "error_type": "IndexError",
  "message": "list index out of range",
  "cause": "Accesso a un indice inesistente.",
  "solution": "Controllare la lunghezza della lista prima di accedere all’indice.",
  "related_concepts": ["lista", "indice", "len"]
}
```

### 7.6 Modulo Memory Search

Serve a cercare nella memoria.

Nella M01 può essere una ricerca semplice testuale.

Non serve ancora ricerca semantica con embeddings.

Esempio:

```text
GET /memory/search?q=lista
```

Risultato atteso:

- concetti collegati a lista;

- lezioni collegate;

- correzioni collegate;

- errori collegati;

- esempi di codice collegati.

### 7.7 Modulo Ask

Questo modulo simula la prima logica dell’assistente.

Nella M01 non deve ancora essere intelligente come un LLM completo.

Deve fare una cosa semplice ma fondamentale:

- riceve una domanda;

- cerca parole chiave nella memoria;

- recupera concetti, lezioni, correzioni ed errori collegati;

- costruisce una risposta base usando ciò che trova.

Esempio:

```text
{
  "question": "Cos'è una lista in Python?"
}
```

Risposta attesa:

```text
{
  "answer": "Una lista in Python è una struttura dati ordinata, mutabile e indicizzata...",
  "memory_used": {
    "concepts": ["Lista"],
    "corrections": [],
    "bugs": ["IndexError"]
  }
}
```

## 8. API previste nella M01

### Concepts

```text
POST /concepts
GET /concepts
GET /concepts/{id}
PUT /concepts/{id}
DELETE /concepts/{id}
```

### Lessons

```text
POST /lessons
GET /lessons
GET /lessons/{id}
```

### Corrections

```text
POST /corrections
GET /corrections
GET /corrections/{id}
```

### Code Memory

```text
POST /code-memory
GET /code-memory
GET /code-memory/{id}
```

### Bug Memory

```text
POST /bug-memory
GET /bug-memory
GET /bug-memory/{id}
```

### Memory

```text
GET /memory
GET /memory/search?q=
```

### Ask

```text
POST /ask
```

## 9. Database M01

### Tabella concepts

Campi principali:

- id;

- name;

- domain;

- definition;

- difficulty;

- related_concepts;

- examples;

- common_errors;

- teaching_notes;

- created_at;

- updated_at.

Per semplicità, nella M01 i campi multipli possono essere salvati come JSON string.

### Tabella lessons

Campi principali:

- id;

- title;

- concept_id;

- content;

- level;

- created_at;

- updated_at.

### Tabella corrections

Campi principali:

- id;

- type;

- target;

- original_response;

- correction;

- rule_created;

- created_at.

### Tabella code_memories

Campi principali:

- id;

- language;

- topic;

- code;

- explanation;

- tests;

- validated;

- created_at.

### Tabella bug_memories

Campi principali:

- id;

- error_type;

- message;

- cause;

- solution;

- related_concepts;

- created_at.

## 10. Ciclo operativo della M01

Il ciclo operativo minimo sarà:

```text
1. L’utente insegna un concetto.
2. Il sistema salva il concetto.
3. L’utente fa una domanda.
4. Il sistema cerca nella memoria.
5. Il sistema risponde usando la memoria.
6. L’utente corregge la risposta.
7. Il sistema salva la correzione.
8. Alla domanda successiva, il sistema tiene conto della correzione.
```

Questo è il primo comportamento “evolutivo”.

Non è ancora vera autonomia, ma è il primo nucleo del progetto.

## 11. Esempio pratico di flusso M01

### Step 1 — Inserimento concetto

Utente salva:

```text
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

### Step 2 — Domanda

```text
{
  "question": "Cos'è una funzione?"
}
```

### Step 3 — Risposta

Il sistema recupera il concetto “Funzione” e risponde:

```text
Una funzione in Python è un blocco di codice riutilizzabile definito con def.
Serve a evitare duplicazione e organizzare meglio il codice.
```

### Step 4 — Correzione dell’utente

```text
{
  "type": "didactic",
  "target": "Funzione",
  "original_response": "Una funzione serve a evitare duplicazione e organizzare meglio il codice.",
  "correction": "Quando spieghi le funzioni a principianti, devi distinguere subito print da return.",
  "rule_created": "Nelle spiegazioni base sulle funzioni, spiegare sempre la differenza tra print e return."
}
```

### Step 5 — Domanda successiva

```text
{
  "question": "Spiegami le funzioni in Python da principiante."
}
```

Il sistema ora deve includere la correzione:

```text
Una funzione è un blocco di codice riutilizzabile definito con def.

Attenzione: print e return non sono la stessa cosa.
print mostra un valore a schermo.
return restituisce un valore al codice che ha chiamato la funzione.
```

Questo dimostra il primo apprendimento persistente.

## 12. Livello di autonomia raggiunto dalla M01

La M01 punta al livello:

```text
Livello 2 — Memoria persistente
```

Con una prima introduzione al:

```text
Livello 3 — Tutor tecnico
```

Non siamo ancora al developer autonomo.

La M01 deve solo dimostrare che l’assistente può:

- ricordare;

- recuperare;

- correggersi;

- migliorare una risposta futura.

## 13. Task tecnici della M01

### Fase M01.1 — Setup progetto

Obiettivi:

- creare repository;

- creare ambiente virtuale;

- installare FastAPI;

- installare SQLAlchemy;

- installare pytest;

- configurare SQLite;

- creare struttura cartelle.

Deliverable:

- progetto avviabile;

- endpoint health check funzionante.

Endpoint minimo:

```text
GET /health
```

Risposta:

```text
{
  "status": "ok",
  "project": "Python Developer AI Evolutivo",
  "milestone": "M01"
}
```

### Fase M01.2 — Database e modelli

Obiettivi:

- configurare connessione SQLite;

- creare modelli SQLAlchemy;

- creare tabelle;

- preparare sessione database.

Deliverable:

- database locale funzionante;

- modelli principali creati.

### Fase M01.3 — Schemi Pydantic

Obiettivi:

- creare schemi request/response;

- separare input e output;

- validare i dati.

Deliverable:

- schema ConceptCreate;

- schema ConceptRead;

- schema CorrectionCreate;

- schema CorrectionRead;

- schema BugMemoryCreate;

- schema BugMemoryRead.

### Fase M01.4 — CRUD Concepts

Obiettivi:

- creare concetto;

- leggere lista concetti;

- leggere concetto singolo;

- modificare concetto;

- cancellare concetto.

Deliverable:

- endpoint /concepts funzionanti;

- test base.

### Fase M01.5 — CRUD Corrections

Obiettivi:

- salvare correzione;

- leggere correzioni;

- collegare correzione a un target.

Deliverable:

- endpoint /corrections funzionanti;

- test base.

### Fase M01.6 — Bug Memory e Code Memory

Obiettivi:

- salvare errori Python comuni;

- salvare esempi di codice;

- salvare eventuali test associati.

Deliverable:

- endpoint /bug-memory;

- endpoint /code-memory.

### Fase M01.7 — Memory Search

Obiettivi:

- cercare tra concetti;

- cercare tra correzioni;

- cercare tra bug;

- cercare tra esempi codice.

Deliverable:

- endpoint /memory/search?q=....

### Fase M01.8 — Ask Service base

Obiettivi:

- ricevere una domanda;

- cercare parole chiave nella memoria;

- recuperare dati rilevanti;

- comporre una risposta base;

- mostrare quali memorie sono state usate.

Deliverable:

- endpoint /ask;

- risposta con answer;

- risposta con memory_used.

### Fase M01.9 — Test automatici

Obiettivi:

- test endpoint health;

- test creazione concetto;

- test lettura concetto;

- test creazione correzione;

- test ricerca memoria;

- test ask base.

Deliverable:

- test pytest funzionanti;

- comando test documentato.

### Fase M01.10 — README M01

Obiettivi:

- spiegare cos’è il progetto;

- spiegare cosa contiene la M01;

- spiegare come installare;

- spiegare come avviare;

- spiegare come testare;

- spiegare gli endpoint.

Deliverable:

- README.md completo.

## 14. Criteri di completamento della M01

La Milestone 01 può essere considerata completata quando:

- il progetto FastAPI parte correttamente;

- SQLite viene creato correttamente;

- gli endpoint principali sono disponibili;

- è possibile creare concetti Python;

- è possibile salvare correzioni;

- è possibile salvare bug memory;

- è possibile salvare code memory;

- è possibile cercare nella memoria;

- /ask recupera dati dalla memoria;

- i test base passano;

- il README spiega come usare il progetto.

## 15. Output finale della M01

Al termine della M01 dovremo avere:

```text
python-developer-ai/
├── backend FastAPI funzionante
├── database SQLite
├── memoria concetti
├── memoria correzioni
├── memoria bug
├── memoria esempi codice
├── endpoint ask base
├── test pytest
└── README tecnico
```

## 16. Regola strategica della M01

La M01 non deve sembrare impressionante.

Deve essere solida.

Il successo della M01 non si misura da quanto l’assistente sembra intelligente, ma da quanto bene riesce a conservare, recuperare e aggiornare conoscenza.

Questa è la base su cui costruiremo tutto il resto.

## 17. Nome tecnico della milestone

Nome consigliato:

```text
M01 — Memory Core MVP
```

Descrizione:

```text
Prima implementazione del nucleo di memoria persistente del Python Developer AI Evolutivo.
```

## 18. Prossima milestone prevista

Dopo la M01, la milestone successiva sarà:

```text
M02 — AI Layer e Conversation Manager
```

Obiettivo M02:

- collegare un LLM via API;

- creare il Conversation Manager;

- usare la memoria nel prompt;

- distinguere tra conoscenza salvata e nuova proposta;

- iniziare a trasformare il backend in un vero assistente conversazionale.
