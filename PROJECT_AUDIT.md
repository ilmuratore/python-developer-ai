# Audit documentale e tecnico del progetto

**Progetto:** Python Developer AI Evolutivo  
**Data audit:** 10 luglio 2026  
**Ambito:** paper fondativo, documenti M01-M03, README, codice applicativo, configurazione e test  
**Stato dell'audit:** completato; nessun file applicativo modificato

**Aggiornamento 11 luglio 2026:** la baseline Git sicura è stata pubblicata su `origin/main` e il finding M01-01 è stato risolto sul branch `codex/close-m01`. Lessons dispone ora di service, route e test; la suite aggiornata conta 22 test passanti e i controlli Ruff/Black passano.

## 1. Obiettivo

Questo documento consolida:

1. le incongruenze tra i paper e i README;
2. lo stato realmente osservabile dell'implementazione;
3. il punto esatto raggiunto rispetto alla Milestone 03;
4. le correzioni consigliate prima di proseguire con lo sviluppo.

L'audit distingue sempre tra:

- **specificato**: presente nei paper o nei README;
- **implementato**: presente nel codice;
- **verificato**: coperto da test o da una prova operativa;
- **non dimostrato**: potrebbe funzionare, ma manca evidenza ripetibile;
- **assente**: non presente nel repository.

## 2. Sintesi esecutiva

| Area | Valutazione | Sintesi |
|---|---|---|
| M01 | Completata | Il nucleo di memoria e il modulo Lessons rispettano il contratto M01 e sono coperti da test. |
| M02 | Implementata con riserve | Esistono client LLM, prompt, intenti, orchestrazione e `/chat`, ma l'integrazione reale con LM Studio non è verificata e il Conversation Manager è single-turn. |
| M03 | Non iniziata | 0/10 fasi della roadmap interna completate; nessun componente semantico presente. |
| Documentazione | Non ancora normativa | Contratti API, packaging e stati milestone differiscono tra i file. |
| Test | Verdi ma incompleti | 18 test passano; coprono M01 e una M02 prevalentemente mockata. |
| Qualità | Da sistemare | Ruff e Black non passano. |
| Repository | Baseline sicura | `main` è pubblicato; `.env`, `memory.db` e cache sono esclusi da Git. |

### Verdetto

La dicitura del README **"M03 - Prossima milestone"** è coerente con il codice: la M03 non è stata ancora avviata. Le fondamenta M01/M02 sono presenti, ma prima di iniziare M03 è opportuno chiudere le incongruenze P0 e P1 riportate in questo documento.

## 3. Fonti analizzate

### Documenti

- `papers/Paper Fondativo e Documento di Istruzioni.docx`
- `papers/Milestone 01 - Python Developer AI Evolutivo.docx`
- `papers/Milestone 02.docx`
- `papers/Milestone 03 - Memoria Semantica e Retrieval Avanzato.docx`
- `README.md`
- `README_M02_PATCH.md`

### Implementazione

- `app/core/`
- `app/models/`
- `app/schemas/`
- `app/routes/`
- `app/services/`
- `app/main.py`
- `pyproject.toml`
- `.env.example`
- `.gitignore`
- `tests/`

Il contenuto del file locale `.env` non è stato letto né riportato.

## 4. Verifiche eseguite

### 4.1 Test automatici

Comando:

```text
uv run pytest -p no:cacheprovider -v
```

Esito:

```text
18 passed, 26 warnings in 0.22s
```

Il risultato conferma il dato del README, salvo la normale variazione del tempo di esecuzione.

### 4.2 Qualità statica

```text
uv run ruff check app tests
uv run black --check app tests
```

Esito:

- Ruff: 6 errori, di cui 3 correggibili automaticamente;
- Black: 43 file da riformattare;
- Black segnala inoltre una configurazione target non esplicita rispetto a Python 3.14.

### 4.3 LLM locale

Verifica eseguita il 10 luglio 2026:

```text
GET http://localhost:1234/v1/models
```

Esito: connessione rifiutata; il server LM Studio non era attivo durante l'audit. Questo non dimostra che non sia mai stato collaudato, ma impedisce di considerare verificato oggi il criterio operativo M02.

### 4.4 Stato Git

Al momento dell'audit il repository non conteneva commit e i file locali sensibili non erano esclusi. Il gap è stato risolto: `main` è pubblicato su GitHub e `.gitignore` esclude `.env`, database locali, virtual environment e cache.

## 5. Stato reale della M01

### 5.1 Parti implementate

| Requisito | Stato | Evidenza principale |
|---|---|---|
| Backend FastAPI | Implementato | `app/main.py:14-18` |
| SQLite e SQLAlchemy | Implementato | `app/database.py:6-21` |
| Concepts CRUD completo | Implementato e testato | `app/routes/concepts.py:20-104`; `tests/test_concepts.py:4-60` |
| Corrections create/list/read | Implementato | `app/routes/corrections.py:19-70` |
| Bug Memory create/list/read | Implementato | `app/routes/bug_memory.py:18-60` |
| Code Memory create/list/read | Implementato | `app/routes/code_memory.py:18-60` |
| Memory overview | Implementato e testato | `app/routes/memory.py:13-15`; `tests/test_memory_and_ask.py:74-86` |
| Ricerca testuale | Implementata e testata | `app/services/memory_service.py:99-184` |
| `/ask` basato sulla memoria | Implementato e testato | `app/services/ask_service.py:231-262` |
| Schemi delle correzioni | Coerenti con gli otto tipi M01 | `app/schemas/correction_schema.py:7-16` |

### 5.2 Gap M01

#### M01-01 - Modulo Lessons incompleto - risolto l'11 luglio 2026

Al momento dell'audit il paper M01 richiedeva:

- `POST /lessons`;
- `GET /lessons`;
- `GET /lessons/{id}`.

Nel codice esistono modello, schema e tabella:

- `app/models/lesson.py:9-34`;
- `app/schemas/lesson_schema.py:6-29`.

Non esistevano però:

- `app/routes/lessons.py`;
- `app/services/lesson_service.py`;
- registrazione del router in `app/main.py`;
- test Lessons.

Il gap è stato chiuso aggiungendo `app/services/lesson_service.py`, `app/routes/lessons.py`, la registrazione del router e `tests/test_lessons.py`. Le lezioni possono ora essere create, elencate e lette tramite l'API documentata.

#### M01-02 - Lifecycle delle memorie non uniforme - decisione documentata

Solo Concept dispone di update e delete. Correction, Bug Memory e Code Memory sono append/read-only; Lesson ha uno schema update ma nessuna API. Il paper fondativo richiede che l'utente possa vedere, modificare e cancellare memoria errata.

La M01 mantiene intenzionalmente il contratto originale: CRUD completo per Concept e create/list/read per gli altri tipi. Il lifecycle generalizzato resta un prerequisito M03, perché ogni aggiornamento o eliminazione dovrà sincronizzare gli embedding.

#### M01-03 - Test CRUD sbilanciati - risolto l'11 luglio 2026

Sono stati aggiunti test create/list/read/not-found per Lessons, Corrections, Bug Memory e Code Memory. Concepts mantiene il test CRUD completo previsto dal suo contratto M01.

## 6. Stato reale della M02

### 6.1 Parti implementate

| Requisito | Stato | Evidenza principale |
|---|---|---|
| Configurazione LLM locale | Implementata | `app/core/llm_config.py:6-24` |
| Client OpenAI-compatible | Implementato | `app/services/local_llm_client.py:17-87` |
| PromptBuilder | Implementato | `app/services/prompt_builder.py:10-103` |
| IntentAnalyzer | Implementato | `app/services/intent_analyzer.py:6-60` |
| Risoluzione automatica modalità | Implementata | `app/services/conversation_service.py:65-80` |
| ConversationService | Implementato come orchestratore single-turn | `app/services/conversation_service.py:18-63` |
| ResponseComposer | Implementato | `app/services/response_composer.py:10-49` |
| `POST /chat` | Implementato | `app/routes/chat.py:9-15` |
| Memoria riportata nella response | Implementata | `app/schemas/chat_schema.py:46-53` |
| Timeout/connessione/errori HTTP/risposta vuota | Gestiti nel client | `app/services/local_llm_client.py:39-67` |
| Test automatici M02 con mock | Implementati e passanti | `tests/test_chat.py`; `tests/test_conversation_service.py` |

### 6.2 Gap M02

#### M02-01 - `/chat` non usa il MemoryService documentato - priorità P0

Il flusso documentato è `ConversationService -> MemoryService/Memory Retriever`. Il codice implementa invece cinque query direttamente dentro `ConversationService` (`app/services/conversation_service.py:82-246`).

Esistono così tre retrieval testuali differenti:

1. `/memory/search`: query completa e scansione delle tabelle (`memory_service.py`);
2. `/ask`: estrazione keyword, chiamate multiple e deduplica (`ask_service.py`);
3. `/chat`: token, query SQL `ILIKE` e limite per categoria (`conversation_service.py`).

Conseguenze:

- `/chat` può non trovare memoria che `/memory/search` trova;
- campi come `related_concepts`, `examples`, `common_errors`, `teaching_notes` e test associati non sono ricercati allo stesso modo;
- la M03 non dispone di un retriever testuale unico da integrare con quello semantico.

#### M02-02 - Code Memory non validate usate nel prompt - priorità P0

Lo schema consente `validated=False` (`app/schemas/code_memory_schema.py:14`), ma `/chat` non filtra questo campo (`app/services/conversation_service.py:216-245`) e il PromptBuilder inserisce comunque il codice (`app/services/prompt_builder.py:99-103`).

Questo contrasta con la promessa documentale di usare esempi di codice validati.

#### M02-03 - Conversation Manager solo single-turn - priorità P1

`ChatRequest` contiene soltanto `message` e `mode` (`app/schemas/chat_schema.py:30-32`). Non esistono:

- `conversation_id`;
- cronologia dei messaggi;
- obiettivo della conversazione;
- domande aperte;
- decisioni prese.

Il componente è un buon orchestratore di singola richiesta, ma non implementa ancora il Conversation Manager persistente descritto nel paper fondativo. Occorre decidere se documentare esplicitamente M02 come single-turn o introdurre una milestone dedicata alle conversazioni persistenti.

#### M02-04 - `learn_concept` e `save_correction` non salvano - priorità P1

Gli intenti sono riconosciuti, ma il flusso esegue sempre retrieval, prompt e chiamata LLM. Non chiama servizi di scrittura. Il nome `save_correction` può quindi comunicare una persistenza che non avviene.

Il paper M02 rinvia il salvataggio automatico avanzato; questa limitazione va resa esplicita nel README e nel contratto API.

#### M02-05 - Modalità operative prevalentemente nominali - priorità P1

La modalità viene risolta correttamente, ma il PromptBuilder inserisce soltanto il suo nome. Non esistono istruzioni o strategie distinte per Student, Tutor, Developer, Tester, Debugger, Reviewer e Architect. Inoltre nessun intento automatico conduce alla modalità Architect.

#### M02-06 - Preferenze e decisioni progettuali senza persistenza - priorità P1

Il prompt afferma che l'assistente usa preferenze dell'utente, ma i soli modelli persistenti sono Concept, Lesson, Correction, BugMemory e CodeMemory. Preferenze, memoria progettuale e decisioni architetturali non hanno un contratto dati.

#### M02-07 - Gestione payload LLM non valido incompleta - priorità P1

`response.json()` è eseguito fuori dal blocco `try` (`app/services/local_llm_client.py:64`). JSON malformato o payload non-dizionario può quindi produrre un errore non controllato invece di `ChatError`.

Non esistono inoltre gestione specifica del prompt troppo lungo o warning quando la memoria è assente.

#### M02-08 - `.env` non caricato dal codice - priorità P1

I valori in `.env.example` e i default Python coincidono, ma `llm_config.py` usa soltanto `os.getenv`. Non è presente `python-dotenv` e non è documentato un loader esterno. La sola copia di `.env.example` in `.env` non configura necessariamente il processo.

#### M02-09 - Collaudo reale non dimostrato - priorità P1

I test `/chat` sostituiscono interamente `ConversationService.chat`; i test del servizio usano un fake LLM e mockano il retrieval. Il test del client copre soltanto `_extract_answer`.

Durante questo audit LM Studio non era raggiungibile. Il codice dell'integrazione esiste, ma i criteri "server risponde" e "LocalLLMClient comunica con il modello" non sono verificati in modo ripetibile.

#### M02-10 - Metadata e health ancora M01 - priorità P1

`app/main.py:14-18`, la root e `/health` dichiarano M01. Il test health fissa esplicitamente `milestone == "M01"`. Inoltre `database: connected` è hard-coded e non esegue una query diagnostica.

## 7. Punto raggiunto nella M03

### 7.1 Verdetto quantitativo

- Fasi interne M03.1-M03.10 completate: **0/10**.
- Criteri di completamento pienamente soddisfatti: **0/16**.
- Criteri parzialmente predisposti: **2/16**:
  - esiste un contenitore generico `memory_used`, ma non distingue retrieval testuale e semantico;
  - il README cita la roadmap M03, ma non contiene istruzioni operative.
- Primo punto da implementare secondo il paper: **M03.1 - configurazione embedding**.

### 7.2 Matrice delle fasi M03

| Fase | Deliverable principale | Stato nel codice | Evidenza |
|---|---|---|---|
| M03.1 | Dipendenze, `embedding_config.py`, variabili ambiente | Assente | `pyproject.toml:7-13`; `.env.example:1-6` |
| M03.2 | `EmbeddingService` | Assente | nessun file o simbolo embedding in `app/` |
| M03.3 | `MemoryEmbedding` e tabella | Assente | `app/models/__init__.py:1-13`; schema DB privo della tabella |
| M03.4 | `SemanticMemoryService` e indicizzazione fonti | Assente | nessun servizio semantico |
| M03.5 | `reindex_all` e `POST /semantic-memory/reindex` | Assente | nessun router semantico registrato |
| M03.6 | `VectorSearchService`, cosine similarity, threshold | Assente | retrieval corrente solo testuale |
| M03.7 | `GET /semantic-memory/search` e response con score | Assente | nessuno schema semantic search |
| M03.8 | `HybridMemoryRetriever`, merge, deduplica e ranking | Assente | `ConversationService._retrieve_memory` è solo testuale |
| M03.9 | `/chat` ibrido e response aggiornata | Assente | `ChatResponse` non espone score/provenienza |
| M03.10 | Test M03 e README operativo | Assente/parziale | nessun test M03; README solo roadmap |

### 7.3 Prerequisiti M03 già disponibili

| Prerequisito | Stato |
|---|---|
| SQLite e SQLAlchemy | Disponibile |
| Cinque modelli di memoria M01 | Disponibili, ma Lessons senza API |
| Ricerca testuale | Disponibile, ma triplicata |
| `/chat` con inserimento memoria nel prompt | Disponibile |
| PromptBuilder | Disponibile |
| LLM locale OpenAI-compatible | Implementato, non verificato operativamente oggi |

### 7.4 Blocchi tecnici prima della M03

1. Il `top_k=5` corrente è applicato cinque volte, una per tipo: il prompt può ricevere fino a 25 record, non i migliori cinque globali.
2. La ricerca testuale non produce un punteggio normalizzato utilizzabile nella formula ibrida.
3. Non esiste una rappresentazione testuale canonica da incorporare per ciascun tipo di memoria.
4. I CRUD non espongono hook uniformi per creare, aggiornare o eliminare embedding.
5. `ChatResponse.memory_used` è `dict[str, list[Any]]`; la response M03 richiede anche campi scalari come `retrieval_mode`.
6. Non esiste una strategia di migrazione/versionamento: lo schema viene creato con `Base.metadata.create_all()`.

## 8. Incongruenze documentazione-codice consolidate

| ID | Priorità | Incongruenza | Situazione osservata |
|---|---|---|---|
| DOC-01 | P0 | Contratto `/chat` non univoco | Il codice segue l'esempio principale del README; il paper M02 mostra forme diverse e M03 propone una forma incompatibile. |
| DOC-02 | P0 | `requirements.txt` contro `pyproject.toml` | Il repository usa realmente `pyproject.toml` e `uv.lock`; `requirements.txt` non esiste. La patch M02 e i paper sono obsoleti su questo punto. |
| DOC-03 | Risolto | Lessons dichiarato ma non implementato | Service, route, registrazione e test Lessons aggiunti l'11 luglio 2026. |
| DOC-04 | P1 | M02 "completata funzionalmente" | Il core è implementato, ma non esiste prova versionata del collaudo LM Studio; oggi il server non risponde. |
| DOC-05 | P1 | Health e metadata M01 | README dichiara M02 completata; codice e test dichiarano M01. |
| DOC-06 | P1 | Conversation Manager | Il fondativo descrive stato conversazionale; il codice è single-turn. |
| DOC-07 | P1 | Evoluzione automatica | Gli intenti di apprendimento/correzione non aggiornano la memoria. |
| DOC-08 | P1 | Memorie di preferenze/progetto | Promesse nei documenti e nel prompt, ma prive di modello persistente. |
| DOC-09 | P1 | Error handling documentato | Parte degli errori è gestita; JSON invalido e prompt troppo lungo non lo sono. |
| DOC-10 | P1 | M03 ranking | Formula, normalizzazione, soglia e gestione dei risultati presenti in un solo canale non sono definiti in modo deterministico. |
| DOC-11 | P2 | Documento M03 contaminato da markup | Sono presenti `text id=`, `json id=`, fence non chiusi e sezioni con stile errato. |
| DOC-12 | P2 | Patch M02 senza lifecycle | Non è marcata come storica/applicata e prescrive una struttura non più usata. |
| DOC-13 | P2 | Struttura README non reale | Sono elencati `app/core/config.py` e `app/routes/lessons.py`, entrambi assenti. |
| DOC-14 | P2 | Roadmap code generation | Non distingue capacità generica del LLM M02 dai sottosistemi applicativi rinviati a M04. |

## 9. Rischi di repository e sicurezza

### REP-01 - File sensibili/non destinati al versionamento - risolto

La `.gitignore` non esclude:

- `.env`;
- `memory.db`;
- `.pytest_cache/`;
- database SQLite temporanei o backup.

Il rischio è stato risolto prima del primo commit aggiungendo le esclusioni necessarie. È stato inoltre verificato che `.env` e `memory.db` non siano presenti su `origin/main`.

### REP-02 - Nessuna baseline Git - risolto

La baseline intenzionale è stata creata e pubblicata su `origin/main`. Le modifiche successive vengono sviluppate su branch dedicati.

### REP-03 - Database non migrato - priorità P1

`Base.metadata.create_all()` crea tabelle mancanti, ma non versiona modifiche di schema. M03 introduce almeno `MemoryEmbedding`; prima di iniziarla va scelta una strategia di migrazione, preferibilmente Alembic come già ipotizzato nei paper.

## 10. Qualità e copertura test

### Copertura confermata

- health check;
- Concepts CRUD;
- memory overview e ricerca testuale;
- `/ask` con e senza memoria;
- quattro intenti principali;
- contenuto base del prompt;
- ResponseComposer tramite ConversationService;
- gestione di un errore LLM simulato;
- routing `/chat` con servizio completamente mockato.

### Copertura mancante o debole

- Lessons;
- list/read di Correction, Bug Memory e Code Memory;
- retrieval reale usato da `/chat`;
- modalità `auto` e mapping completo;
- `learn_concept`, `save_correction`, `ask_question`, `explain_code` e casi ambigui;
- HTTP reale del LocalLLMClient;
- timeout, connessione rifiutata, HTTP error e JSON malformato nel client;
- validazione di payload e modalità non supportate;
- memoria voluminosa e limite del prompt;
- esclusione delle Code Memory non validate;
- qualsiasi requisito M03.

## 11. Decisioni architetturali da rendere esplicite

Questi punti non sono dubbi bloccanti per l'audit, ma devono diventare decisioni normative prima dell'implementazione M03.

1. **Fonte normativa:** usare `pyproject.toml` + `uv.lock`; archiviare o aggiornare le istruzioni `requirements.txt`.
2. **Contratto `/chat`:** mantenere compatibilità M02 e aggiungere i metadati M03 in modo tipizzato, anziché sostituire silenziosamente `memory_used`.
3. **Conversazione:** dichiarare M02 single-turn e pianificare la persistenza conversazionale separatamente, oppure introdurla prima di M03.
4. **Aggiornamento memoria:** decidere se `learn_concept` e `save_correction` siano solo classificazioni o comandi persistenti.
5. **Retrieval testuale:** unificare `/memory/search`, `/ask` e `/chat` dietro un solo servizio.
6. **Ranking ibrido:** definire score testuale, normalizzazione, fallback per canale mancante, deduplica, soglia e `top_k` globale.
7. **Testo canonico embedding:** definire come trasformare ogni memoria in testo e quali metadati conservare.
8. **Versione embedding:** salvare almeno modello, dimensione/versione e impronta del testo per evitare vettori incompatibili o obsoleti.
9. **Migrazioni:** introdurre una strategia versionata prima della tabella `MemoryEmbedding`.
10. **Memorie aggiuntive:** decidere se preferenze e decisioni progettuali diventano tipi autonomi o categorie di Correction/Lesson.

## 12. Piano di correzione consigliato

### Fase A - Mettere in sicurezza e creare la baseline

1. aggiornare `.gitignore`;
2. escludere `.env`, `memory.db`, cache e database locali;
3. decidere quali paper versionare;
4. creare il primo commit di baseline;
5. marcare `README_M02_PATCH.md` come storico oppure rimuoverlo dal percorso operativo.

### Fase B - Chiudere formalmente M01

1. implementare service e route Lessons;
2. registrare il router;
3. aggiungere test CRUD/lettura Lessons;
4. completare i test di Correction, Bug Memory e Code Memory;
5. aggiornare la sezione M01 del README;
6. decidere il lifecycle update/delete delle memorie.

### Fase C - Stabilizzare e chiudere M02

1. scegliere un unico `MemoryRetriever` testuale;
2. fare usare quel servizio a `/memory/search`, `/ask` e `/chat`;
3. filtrare le Code Memory non validate;
4. tipizzare `ChatResponse.memory_used`;
5. allineare metadata e health a M02;
6. chiarire il significato di Conversation Manager e degli intenti di salvataggio;
7. rendere esplicito il caricamento della configurazione ambiente;
8. completare error handling e test HTTP del LocalLLMClient;
9. registrare un test manuale/smoke ripetibile con LM Studio;
10. portare Ruff e Black a esito positivo.

### Fase D - Normalizzare la specifica M03

1. ripulire il DOCX dai residui di markup;
2. fissare il contratto di response compatibile con M02;
3. definire ranking e normalizzazione;
4. definire testo canonico, metadati e versionamento embedding;
5. definire strategia di migrazione;
6. trasformare i criteri M03 in test di accettazione tracciabili.

### Fase E - Implementare M03

Riprendere dalla fase **M03.1 - configurazione embedding**, quindi procedere nell'ordine M03.1-M03.10 previsto dal paper, con un test gate al termine di ogni fase.

## 13. Gate consigliato prima di iniziare M03

M03 dovrebbe iniziare solo quando sono vere tutte queste condizioni:

- [x] `.env` e `memory.db` sono esclusi da Git;
- [x] esiste una baseline Git;
- [x] Lessons è accessibile e testato;
- [ ] esiste un solo retriever testuale;
- [ ] Code Memory non validate non entrano nel prompt;
- [ ] il contratto `/chat` è normativo e tipizzato;
- [ ] health e metadata riflettono lo stato reale;
- [x] `pytest` passa;
- [x] Ruff passa;
- [x] Black passa;
- [ ] è disponibile un test smoke LM Studio ripetibile oppure M02 è dichiarata esplicitamente "code-complete, integration pending";
- [ ] la specifica M03 è ripulita e approvata.

## 14. Conclusione

Il progetto dispone di una base concreta e funzionante: memoria persistente, ricerca testuale, endpoint `/ask`, integrazione LLM locale e `/chat`. Non è però ancora corretto considerare iniziata la M03.

I primi due passaggi sono stati completati. Il punto di ripartenza corrente non è ancora scrivere `EmbeddingService`, ma:

1. stabilizzare contratto e retrieval M02;
2. rendere normativa la specifica M03;
3. iniziare M03.1.

Seguendo questo ordine, la M03 potrà essere implementata senza propagare le incongruenze attuali nella parte semantica del sistema.
