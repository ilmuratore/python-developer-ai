# Audit documentale e tecnico del progetto

**Progetto:** Python Developer AI Evolutivo  
**Data audit:** 10 luglio 2026  
**Ambito:** paper fondativo, documenti M01-M03, README, codice applicativo, configurazione e test  
**Stato dell'audit:** aggiornato dopo la stabilizzazione M02

**Aggiornamento 11 luglio 2026:** la baseline Git sicura è stata pubblicata su `origin/main` e il finding M01-01 è stato risolto sul branch `codex/close-m01`. Lessons dispone ora di service, route e test; la suite aggiornata conta 22 test passanti e i controlli Ruff/Black passano.

**Aggiornamento 12 luglio 2026:** sul branch `codex/stabilize-m02` sono stati
unificati retrieval e contratti, completati error handling e test di
integrazione, verificato LM Studio con uno smoke test reale e allineata la
documentazione. Stato verificato: 56 test passanti, 1 smoke opzionale saltato,
1 warning esterno; Ruff, Black e lockfile passano.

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
| M02 | Stabilizzata | Contratto single-turn esplicito, retrieval unico, integrazione reale verificata e comportamento documentato. |
| M03 | Non iniziata | 0/10 fasi della roadmap interna completate; nessun componente semantico presente. |
| Documentazione | Allineata per M01/M02 | README operativo e audit riflettono il codice; la patch M02 obsoleta è archiviata. |
| Test | Verdi | 56 test passano; lo smoke LM Studio è opzionale nella suite ordinaria ed è stato eseguito con successo. |
| Qualità | Verificata | Ruff, Black e lockfile passano; resta un warning esterno Starlette/httpx. |
| Repository | Baseline sicura | `main` è pubblicato; `.env`, `memory.db` e cache sono esclusi da Git. |

### Verdetto

La dicitura del README **"M03 - Prossima milestone"** è coerente con il codice:
M01 è completata e M02 è stabilizzata e verificata. Le incongruenze M02 P0/P1
sono state chiuse o trasformate in decisioni esplicite; il prossimo blocco è la
normalizzazione normativa della specifica M03.

## 3. Fonti analizzate

### Documenti

- `papers/Paper Fondativo e Documento di Istruzioni.docx`
- `papers/Milestone 01 - Python Developer AI Evolutivo.docx`
- `papers/Milestone 02.docx`
- `papers/Milestone 03 - Memoria Semantica e Retrieval Avanzato.docx`
- `README.md`
- `docs/archive/README_M02_PATCH.md` (storico, non normativo)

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
56 passed, 1 skipped, 1 warning
```

Il risultato è allineato al README. Lo smoke test è escluso per default perché
richiede LM Studio attivo.

### 4.2 Qualità statica

```text
uv run ruff check app tests
uv run black --check app tests
```

Esito corrente: Ruff e Black passano sull'intero repository; entrambi usano il
target Python 3.14. Anche `uv lock --check` passa.

### 4.3 LLM locale

Verifica eseguita il 10 luglio 2026:

```text
GET http://localhost:1234/v1/models
```

Esito iniziale: connessione rifiutata. Esito aggiornato il 12 luglio 2026: smoke
test ripetibile superato sul profilo configurato, modello presente in
`/v1/models` e risposta non vuota in circa 11 secondi.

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

#### M02-01 - `/chat` non usa il MemoryService documentato - risolto

Il flusso documentato è `ConversationService -> MemoryService/Memory Retriever`. Il codice implementa invece cinque query direttamente dentro `ConversationService` (`app/services/conversation_service.py:82-246`).

Esistono così tre retrieval testuali differenti:

1. `/memory/search`: query completa e scansione delle tabelle (`memory_service.py`);
2. `/ask`: estrazione keyword, chiamate multiple e deduplica (`ask_service.py`);
3. `/chat`: token, query SQL `ILIKE` e limite per categoria (`conversation_service.py`).

Conseguenze:

- `/chat` può non trovare memoria che `/memory/search` trova;
- campi come `related_concepts`, `examples`, `common_errors`, `teaching_notes` e test associati non sono ricercati allo stesso modo;
- la M03 non dispone di un retriever testuale unico da integrare con quello semantico.

La stabilizzazione M02 ha introdotto `TextMemoryRetriever`, usato da
`/memory/search`, `/ask` e `/chat`. Matching, campi ricercati, serializzazione e
ordinamento sono ora definiti in un solo punto e coperti da test di equivalenza.

#### M02-02 - Code Memory non validate usate nel prompt - risolto

Lo schema consente `validated=False` (`app/schemas/code_memory_schema.py:14`), ma `/chat` non filtra questo campo (`app/services/conversation_service.py:216-245`) e il PromptBuilder inserisce comunque il codice (`app/services/prompt_builder.py:99-103`).

Questo contrasta con la promessa documentale di usare esempi di codice validati.

Il retriever accetta ora il vincolo `validated_code_only`: `/ask` e `/chat` lo
abilitano, mentre `/memory/search` mantiene visibili tutti i record per
l'ispezione. Test unitari ed end-to-end verificano che il codice non validato non
raggiunga il prompt.

#### M02-03 - Conversation Manager solo single-turn - risolto

`ChatRequest` contiene soltanto `message` e `mode` (`app/schemas/chat_schema.py:30-32`). Non esistono:

- `conversation_id`;
- cronologia dei messaggi;
- obiettivo della conversazione;
- domande aperte;
- decisioni prese.

Decisione formalizzata durante la stabilizzazione M02: il componente è
normativamente un orchestratore single-turn. Il contratto API e OpenAPI rifiuta
campi extra come `conversation_id` e `history`; README e test dichiarano che non
esiste stato implicito tra chiamate. Il Conversation Manager persistente resta
rinviato a una milestone dedicata e non è un prerequisito M03.

#### M02-04 - `learn_concept` e `save_correction` non salvano - risolto

Gli intenti sono riconosciuti, ma il flusso esegue sempre retrieval, prompt e chiamata LLM. Non chiama servizi di scrittura. Il nome `save_correction` può quindi comunicare una persistenza che non avviene.

Decisione formalizzata durante la stabilizzazione M02: entrambi gli intenti sono
classificativi e non persistenti. Il contratto restituisce un warning, il prompt
vieta di dichiarare un salvataggio inesistente e i test verificano che il
database non venga modificato. Il salvataggio conversazionale è rinviato a una
milestone futura con estrazione strutturata, validazione, conferma e deduplica.

#### M02-05 - Modalità operative prevalentemente nominali - risolto

Il PromptBuilder applica ora istruzioni distinte per Student, Tutor, Developer,
Tester, Debugger, Reviewer e Architect. Il nuovo intento
`design_architecture` conduce automaticamente alla modalità Architect. I test
verificano una caratteristica normativa specifica per ogni strategia.

#### M02-06 - Preferenze e decisioni progettuali senza persistenza - risolto

La promessa non supportata è stata rimossa. Il prompt vieta esplicitamente di
inventare preferenze o decisioni progettuali e usa soltanto la memoria realmente
fornita. Eventuali tipi persistenti dedicati restano una capacità futura, non un
requisito M02.

#### M02-07 - Gestione payload LLM non valido incompleta - risolto

`response.json()` è eseguito fuori dal blocco `try` (`app/services/local_llm_client.py:64`). JSON malformato o payload non-dizionario può quindi produrre un errore non controllato invece di `ChatError`.

La stabilizzazione M02 gestisce ora JSON malformato, payload inatteso, modello
non disponibile, finestra di contesto superata, limite token, risposta vuota e
le precedenti classi di errore HTTP/rete. Tutti i casi diventano
`LocalLLMError` con un tipo stabile riportato da `/chat`. L'assenza di memoria
produce inoltre un warning esplicito. I test usano `httpx.MockTransport` e non
richiedono LM Studio attivo.

#### M02-08 - `.env` non caricato dal codice - risolto

La stabilizzazione M02 ha introdotto `python-dotenv`: `llm_config.py` carica
automaticamente il `.env` dalla root senza sovrascrivere le variabili già
presenti nel processo. I profili passati con `uv --env-file` hanno quindi
priorità. Test isolati verificano sia il caricamento sia la precedenza, senza
leggere il file `.env` reale.

#### M02-09 - Collaudo reale non dimostrato - risolto

I test `/chat` sostituiscono interamente `ConversationService.chat`; i test del servizio usano un fake LLM e mockano il retrieval. Il test del client copre soltanto `_extract_answer`.

Durante questo audit LM Studio non era raggiungibile. Il codice dell'integrazione esiste, ma i criteri "server risponde" e "LocalLLMClient comunica con il modello" non sono verificati in modo ripetibile.

Aggiornamento stabilizzazione M02: è ora presente un test deterministico
end-to-end di `/chat` che usa route, database, endpoint di scrittura M01,
retriever, PromptBuilder, LocalLLMClient e ResponseComposer reali; viene simulato
soltanto il confine HTTP LM Studio. Il test verifica anche l'esclusione del
codice non validato. Resta da versionare lo smoke test opzionale contro un
server LM Studio realmente attivo.

È stato inoltre aggiunto `tests/test_lm_studio_smoke.py`, escluso dalla suite
ordinaria e attivabile con `RUN_LM_STUDIO_SMOKE=1`. Verifica l'ID attraverso
`/v1/models` ed esegue una generazione reale con `LocalLLMClient`.

Lo smoke test è stato eseguito con successo il 12 luglio 2026 sul profilo locale
configurato: il modello è stato trovato e la generazione ha prodotto testo non
vuoto in circa 11 secondi.

#### M02-10 - Metadata e health ancora M01 - risolto

La stabilizzazione M02 ha aggiornato metadata, root e OpenAPI alla versione
`0.2.0`/M02. `/health` esegue ora `SELECT 1`, restituisce HTTP `200` quando il
database risponde e HTTP `503` senza esporre dettagli interni quando non è
disponibile. Lo startup usa inoltre il lifespan FastAPI al posto di `on_event`.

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
| Cinque modelli di memoria M01 | Disponibili; Lessons espone create/list/read |
| Ricerca testuale | Disponibile tramite un unico `TextMemoryRetriever` |
| `/chat` con inserimento memoria nel prompt | Disponibile |
| PromptBuilder | Disponibile |
| LLM locale OpenAI-compatible | Implementato e verificato con smoke test reale |

### 7.4 Blocchi tecnici prima della M03

1. Il retrieval testuale non applica ancora uno score o un `top_k` globale: con molta memoria il prompt può crescere senza ranking.
2. La ricerca testuale non produce un punteggio normalizzato utilizzabile nella formula ibrida.
3. Non esiste una rappresentazione testuale canonica da incorporare per ciascun tipo di memoria.
4. I CRUD non espongono hook uniformi per creare, aggiornare o eliminare embedding.
5. `ChatResponse.memory_used` è tipizzato; M03 dovrà estenderlo in modo retrocompatibile con score e provenienza del retrieval.
6. Non esiste una strategia di migrazione/versionamento: lo schema viene creato con `Base.metadata.create_all()`.

## 8. Incongruenze documentazione-codice consolidate

| ID | Priorità | Incongruenza | Situazione osservata |
|---|---|---|---|
| DOC-01 | P0 | Contratto `/chat` non univoco | Il codice segue l'esempio principale del README; il paper M02 mostra forme diverse e M03 propone una forma incompatibile. |
| DOC-02 | P0 | `requirements.txt` contro `pyproject.toml` | Il repository usa realmente `pyproject.toml` e `uv.lock`; `requirements.txt` non esiste. La patch M02 e i paper sono obsoleti su questo punto. |
| DOC-03 | Risolto | Lessons dichiarato ma non implementato | Service, route, registrazione e test Lessons aggiunti l'11 luglio 2026. |
| DOC-04 | P1 | M02 "completata funzionalmente" | Il core è implementato, ma non esiste prova versionata del collaudo LM Studio; oggi il server non risponde. |
| DOC-05 | Risolto | Health e metadata M01 | Metadata, root, OpenAPI e health dichiarano M02; il database viene verificato con una query reale. |
| DOC-06 | Risolto | Conversation Manager | M02 è dichiarata e testata come single-turn; la persistenza conversazionale è rinviata. |
| DOC-07 | Risolto | Evoluzione automatica | Gli intenti sono classificativi in M02; il salvataggio conversazionale è pianificato per una milestone futura. |
| DOC-08 | Risolto | Memorie di preferenze/progetto | M02 non ne promette la persistenza e vieta al modello di inventarle; tipi dedicati sono rinviati. |
| DOC-09 | Risolto | Error handling documentato | Errori rete, HTTP, modello, contesto, JSON, payload, token e risposta vuota hanno tipi stabili e test locali. |
| DOC-10 | P1 | M03 ranking | Formula, normalizzazione, soglia e gestione dei risultati presenti in un solo canale non sono definiti in modo deterministico. |
| DOC-11 | P2 | Documento M03 contaminato da markup | Sono presenti `text id=`, `json id=`, fence non chiusi e sezioni con stile errato. |
| DOC-12 | Risolto | Patch M02 senza lifecycle | Spostata in `docs/archive` con avviso esplicito di documento non normativo. |
| DOC-13 | Risolto | Struttura README non reale | Struttura aggiornata ai file applicativi e all'archivio documentale correnti. |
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

- health check reale e failure database;
- lifecycle M01 previsto per tutti i cinque tipi di memoria;
- overview, retriever testuale unico e `/ask`;
- contratto tipizzato e OpenAPI di `/chat`;
- modalità operative, intenti e selezione `auto`;
- assenza di persistenza implicita e rifiuto della cronologia M02;
- PromptBuilder e filtro delle Code Memory non validate;
- tassonomia completa degli errori `LocalLLMClient` tramite HTTP simulato;
- flusso end-to-end `/chat` con database e memoria reali;
- smoke test ripetibile eseguito contro LM Studio reale.

### Copertura mancante o rinviata

- stress test con memoria voluminosa e budget del prompt;
- confronto qualitativo ripetibile tra modelli diversi;
- persistenza conversazionale e salvataggio automatico, fuori scope M02;
- qualsiasi requisito M03.

## 11. Decisioni architetturali da rendere esplicite

Questi punti non sono dubbi bloccanti per l'audit, ma devono diventare decisioni normative prima dell'implementazione M03.

1. **Fonte normativa:** usare `pyproject.toml` + `uv.lock`; archiviare o aggiornare le istruzioni `requirements.txt`.
2. **Contratto `/chat`:** mantenere compatibilità M02 e aggiungere i metadati M03 in modo tipizzato, anziché sostituire silenziosamente `memory_used`.
3. **Conversazione - deciso:** M02 è single-turn; la persistenza conversazionale sarà pianificata separatamente e non blocca M03.
4. **Aggiornamento memoria - deciso:** in M02 `learn_concept` e `save_correction` sono classificazioni non persistenti; l'automazione richiederà una milestone futura.
5. **Retrieval testuale:** unificare `/memory/search`, `/ask` e `/chat` dietro un solo servizio.
6. **Ranking ibrido:** definire score testuale, normalizzazione, fallback per canale mancante, deduplica, soglia e `top_k` globale.
7. **Testo canonico embedding:** definire come trasformare ogni memoria in testo e quali metadati conservare.
8. **Versione embedding:** salvare almeno modello, dimensione/versione e impronta del testo per evitare vettori incompatibili o obsoleti.
9. **Migrazioni:** introdurre una strategia versionata prima della tabella `MemoryEmbedding`.
10. **Memorie aggiuntive:** decidere se preferenze e decisioni progettuali diventano tipi autonomi o categorie di Correction/Lesson.

## 12. Piano di correzione originario

Le fasi A-C descritte sotto sono state completate; la fase D è il prossimo
blocco operativo dopo il merge della stabilizzazione M02.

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
- [x] esiste un solo retriever testuale;
- [x] Code Memory non validate non entrano nel prompt;
- [x] il contratto `/chat` è normativo e tipizzato;
- [x] health e metadata riflettono lo stato reale;
- [x] `pytest` passa;
- [x] Ruff passa;
- [x] Black passa;
- [x] è disponibile ed è stato eseguito un test smoke LM Studio ripetibile;
- [ ] la specifica M03 è ripulita e approvata.

## 14. Conclusione

Il progetto dispone di una base M01/M02 stabilizzata e verificata: memoria
persistente, retrieval testuale unico, `/ask`, `/chat`, integrazione LLM locale,
contratti tipizzati e test automatici/smoke. M03 non è ancora iniziata.

Il punto di ripartenza corrente non è ancora scrivere `EmbeddingService`, ma:

1. rendere normativa la specifica M03;
2. trasformarne i criteri in test di accettazione;
3. iniziare M03.1.

Seguendo questo ordine, la M03 potrà essere implementata senza propagare le incongruenze attuali nella parte semantica del sistema.
