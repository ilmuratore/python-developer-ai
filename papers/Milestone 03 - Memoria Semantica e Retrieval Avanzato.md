# Milestone 03 — Memoria Semantica e Retrieval Avanzato

**Stato:** specifica normativa approvata  
**Versione:** 1.0  
**Data:** 12 luglio 2026

| Campo | Valore |
| --- | --- |
| Progetto | Python Developer AI Evolutivo |
| Versione documento | 1.0 normativa |
| Data | 12 luglio 2026 |
| Prerequisiti | M01 completata; M02 stabilizzata e verificata |
| Stato | Approvata; pronta per l'avvio di M03.1 |

| Decisione |
| --- |
| Questo documento sostituisce integralmente la bozza M03 precedente. README.md descrive lo stato operativo; questa specifica definisce il contratto futuro M03. |

# 1. Scopo e perimetro

M03 introduce embedding locali, ricerca semantica e retrieval ibrido per recuperare memorie pertinenti anche quando query e contenuto salvato usano parole differenti. M03 estende la memoria relazionale M01 e il flusso single-turn M02 senza sostituirli.

| Incluso | Escluso |
| --- | --- |
| Embedding locali e versionati | Knowledge graph, Neo4j o database vettoriali esterni |
| Ricerca semantica e cosine similarity | Agenti autonomi, sandbox e lettura repository |
| Ranking ibrido globale e deduplica | Fine-tuning, training e API a pagamento |
| Reindex, status e integrazione /chat | Persistenza conversazionale e salvataggio automatico da chat |

# 2. Principi normativi

- Locale per impostazione predefinita: nessun testo di memoria viene inviato a servizi esterni.

- Compatibilità: endpoint e payload M01/M02 restano validi; M03 aggiunge campi senza sostituirli.

- Determinismo: score, soglie, deduplica e ordinamento hanno regole ripetibili e testabili.

- Tracciabilità: ogni risultato identifica fonte, canali di retrieval e versione embedding.

- Qualità: Code Memory non validate non vengono indicizzate né usate nel prompt.

- Coerenza: aggiornamenti ed eliminazioni non possono lasciare embedding obsoleti o orfani.

# 3. Decisioni tecniche

| Area | Decisione normativa |
| --- | --- |
| Libreria | sentence-transformers |
| Modello iniziale | sentence-transformers/all-MiniLM-L6-v2 |
| Storage | SQLite; vettore serializzato in JSON |
| Similarità | Cosine similarity su vettori normalizzati |
| Migrazioni | Alembic; vietato affidare M03 al solo create_all |
| Configurazione | .env automatico, variabili di processo prioritarie |
| Ranking | Fusione testuale/semantica, soglia finale 0.55, top_k globale 5 |

# 4. Architettura

```text
POST /chat
  -> ConversationService
  -> IntentAnalyzer
  -> HybridMemoryRetriever
       -> TextMemoryRetriever (M02)
       -> EmbeddingService -> VectorSearchService
       -> merge, deduplica, ranking globale
  -> PromptBuilder -> LocalLLMClient -> ResponseComposer
```

| Componente | Responsabilità |
| --- | --- |
| EmbeddingService | Carica il modello, normalizza input, genera e valida vettori. |
| SemanticMemoryService | Crea, aggiorna, elimina e rigenera gli embedding delle fonti. |
| VectorSearchService | Calcola cosine similarity, filtra soglia e ordina risultati. |
| HybridMemoryRetriever | Combina canali, deduplica, calcola final_score e applica top_k. |
| PromptBuilder | Riceve solo risultati finali, ordinati e con provenienza esplicita. |

# 5. Configurazione

```text
EMBEDDING_PROVIDER=local
EMBEDDING_MODEL_NAME=sentence-transformers/all-MiniLM-L6-v2
EMBEDDING_BATCH_SIZE=16
SEMANTIC_SEARCH_TOP_K=5
SEMANTIC_SEARCH_MIN_SCORE=0.55
HYBRID_TEXT_WEIGHT=0.40
HYBRID_SEMANTIC_WEIGHT=0.60
```

La configurazione deve essere validata all'avvio del servizio. Pesi negativi, somma dei pesi diversa da 1, top_k minore di 1 o soglie fuori [0,1] sono errori di configurazione controllati.

# 6. Modello dati e migrazione

| Campo MemoryEmbedding | Tipo / vincolo |
| --- | --- |
| id | Integer, primary key |
| source_type | Enum logico: concept, lesson, correction, bug_memory, code_memory |
| source_id | Integer; unique insieme a source_type |
| canonical_text | Text non nullo, testo effettivamente incorporato |
| text_hash | SHA-256 del canonical_text normalizzato |
| embedding | JSON list[float] non vuota |
| model_name | Nome completo del modello embedding |
| model_revision | Revisione o versione applicativa esplicita |
| dimension | Numero componenti del vettore |
| created_at / updated_at | Timestamp UTC timezone-aware |

| Migrazione obbligatoria |
| --- |
| M03.1 introduce Alembic e una baseline coerente con lo schema M02; M03.3 aggiunge MemoryEmbedding. Ogni migrazione deve essere reversibile e testata su database vuoto e database M02 esistente. |

# 7. Testo canonico per tipo di memoria

| Fonte | Campi inclusi in ordine |
| --- | --- |
| concept | name; domain; definition; difficulty; related_concepts; examples; common_errors; teaching_notes |
| lesson | title; level; content; eventuale nome del concept collegato |
| correction | type; target; original_response; correction; rule_created |
| bug_memory | error_type; message; cause; solution; related_concepts |
| code_memory | language; topic; explanation; code; tests; solo se validated=true |

Formato: etichette stabili in minuscolo, valori testuali ripuliti dagli spazi ridondanti, liste nell'ordine salvato e separate da punto e virgola. Campi nulli o vuoti vengono omessi. Il testo canonico è versionato indirettamente tramite model_revision e text_hash.

```text
name: Return
domain: Python
definition: Istruzione che restituisce un valore al chiamante
```

# 8. Lifecycle e consistenza

- Create: generare e salvare memoria ed embedding nella stessa unità di lavoro; il commit avviene solo quando entrambi sono coerenti.

- Update: se cambia text_hash, rigenerare il vettore; se non cambia, aggiornare solo i metadati necessari.

- Delete: eliminare l'embedding associato nella stessa operazione logica.

- Code Memory: validated=false implica assenza dell'embedding; una transizione a false elimina quello esistente.

- Reindex: eseguire upsert di tutte le fonti valide, aggiornare versioni obsolete e rimuovere record orfani.

- Errore embedding: non dichiarare indicizzata una memoria; restituire errore controllato o conteggio failed nel reindex.

# 9. Score testuale

Il canale testuale usa gli stessi token normalizzati di TextMemoryRetriever. Per ogni query si calcola la quota di termini distinti trovati nel testo canonico della fonte:

```text
textual_score = termini_query_distinti_trovati / termini_query_distinti_totali
```

Lo score è in [0,1]. Una query senza termini utili produce nessun risultato. A parità di score si ordina per source_type e source_id per garantire determinismo. M03 può ottimizzare le query, ma non cambiare questa semantica senza aggiornare specifica e test.

# 10. Score semantico e ricerca vettoriale

```text
semantic_score = cosine_similarity(query_embedding, memory_embedding)
```

- I vettori devono avere modello, revisione e dimensione compatibili.

- Risultati con semantic_score < 0.55 vengono esclusi dal canale semantico.

- NaN, infinito, dimensione errata o vettore vuoto sono errori dati e non risultati validi.

- Il servizio ordina per score decrescente e applica un limite interno sufficiente al merge globale.

# 11. Fusione, deduplica e ranking

La chiave unica di deduplica è `(source_type, source_id)`. Per ogni fonte:

```text
se presenti entrambi i canali:
    final_score = 0.40 * textual_score + 0.60 * semantic_score
se presente solo il canale testuale:
    final_score = textual_score
se presente solo il canale semantico:
    final_score = semantic_score
```

La rinormalizzazione sul canale disponibile evita di penalizzare risultati validi trovati da un solo metodo. Dopo il merge si applicano, nell'ordine: soglia finale 0.55, ordinamento per final_score decrescente, semantic_score decrescente, textual_score decrescente, source_type e source_id. Infine si selezionano i primi 5 risultati globali, non 5 per categoria.

| Campo risultato | Significato |
| --- | --- |
| source_type / source_id | Identità della memoria |
| origins | Lista: textual, semantic o entrambe |
| textual_score | Numero in [0,1] o null |
| semantic_score | Numero in [0,1] o null |
| final_score | Score usato per ranking e soglia globale |
| canonical_text | Testo tracciabile utilizzato dal retrieval |

# 12. Contratti API

| Endpoint | Contratto |
| --- | --- |
| GET /semantic-memory/search | Query q non vuota; restituisce risultati semantici con score e metadati. |
| POST /semantic-memory/reindex | Rigenera/upserta embedding; restituisce indexed, updated, skipped, deleted, failed. |
| GET /semantic-memory/status | Modello, revisione, dimensione, conteggi, missing, stale e orphaned. |
| POST /chat | Usa HybridMemoryRetriever; mantiene i campi M02 e aggiunge retrieval tipizzato. |

## 12.1 Compatibilità della response /chat

`answer`, `mode`, `intent`, `memory_used`, `llm`, `warnings` ed `error` restano invariati. M03 aggiunge un campo sibling opzionale `retrieval`; non sostituisce `memory_used`.

```text
{
  "answer": "...",
  "mode": "tutor",
  "intent": "ask_question",
  "memory_used": {"concepts": [], "corrections": [], "lessons": [], "bug_memories": [], "code_memories": []},
  "retrieval": {
    "mode": "hybrid",
    "results": [
      {"source_type": "concept", "source_id": 3, "origins": ["semantic"], "textual_score": null, "semantic_score": 0.92, "final_score": 0.92}
    ]
  },
  "llm": {"provider": "local", "engine": "lm_studio", "model": "..."},
  "warnings": [],
  "error": null
}
```

# 13. Comportamento degradato ed errori

- Modello embedding non disponibile: gli endpoint semantici restituiscono errore controllato; /chat può fare fallback testuale con warning.

- Indice vuoto: ricerca semantica restituisce lista vuota; /chat usa il canale testuale e segnala il fallback.

- Embedding stale o incompatibile: escluso dalla ricerca, contato nello status e corretto dal reindex.

- Un canale fallisce: il retriever usa l'altro solo se disponibile e aggiunge warning con il canale degradato.

- Entrambi i canali falliscono: /chat restituisce un errore controllato, non una falsa risposta basata su memoria inesistente.

# 14. Sicurezza e prestazioni

- Nessun testo o vettore viene inviato fuori dal processo locale.

- Code Memory non validate sono escluse da indicizzazione, search e prompt.

- Reindex usa batch configurabili e non mantiene l'intero dataset duplicato in memoria senza necessità.

- Il prompt riceve al massimo top_k globale e conserva l'ordine di ranking.

- Log e errori non devono includere contenuto completo di memoria o variabili sensibili.

# 15. Criteri di accettazione tracciabili

| ID | Criterio verificabile |
| --- | --- |
| ACC-M03-01 | Configurazione embedding validata e caricabile da .env/profilo. |
| ACC-M03-02 | EmbeddingService produce vettori finiti, non vuoti e della dimensione attesa. |
| ACC-M03-03 | Alembic migra un database M02 esistente e può eseguire downgrade. |
| ACC-M03-04 | MemoryEmbedding impone unicità source_type+source_id e conserva versione/hash. |
| ACC-M03-05 | Il testo canonico di ogni fonte corrisponde alla sezione 7. |
| ACC-M03-06 | Code Memory non validate non hanno embedding e non compaiono nei risultati. |
| ACC-M03-07 | Reindex crea, aggiorna, salta ed elimina record con conteggi corretti. |
| ACC-M03-08 | VectorSearchService filtra soglia, ordina e rifiuta vettori incompatibili. |
| ACC-M03-09 | Lo score testuale segue la formula normativa ed è deterministico. |
| ACC-M03-10 | HybridMemoryRetriever deduplica e rinormalizza quando manca un canale. |
| ACC-M03-11 | Soglia 0.55 e top_k=5 sono applicati globalmente dopo il merge. |
| ACC-M03-12 | Gli endpoint semantic search, reindex e status rispettano gli schemi OpenAPI. |
| ACC-M03-13 | /chat mantiene il contratto M02 e aggiunge retrieval senza breaking change. |
| ACC-M03-14 | Fallback e failure dei canali producono warning/errori controllati. |
| ACC-M03-15 | Test M01/M02 restano verdi; Ruff, Black e lock passano. |
| ACC-M03-16 | README documenta installazione, migrazione, reindex, status e limiti M03. |

# 16. Roadmap di implementazione

| Fase | Deliverable | Gate |
| --- | --- | --- |
| M03.1 | Configurazione, dipendenze e Alembic baseline | ACC-M03-01, ACC-M03-03 |
| M03.2 | EmbeddingService | ACC-M03-02 |
| M03.3 | MemoryEmbedding e migrazione | ACC-M03-03, ACC-M03-04 |
| M03.4 | Testo canonico e SemanticMemoryService | ACC-M03-05, ACC-M03-06 |
| M03.5 | Reindex completo e pulizia orfani | ACC-M03-07 |
| M03.6 | VectorSearchService | ACC-M03-08 |
| M03.7 | Endpoint search/status/reindex | ACC-M03-12 |
| M03.8 | HybridMemoryRetriever | ACC-M03-09, ACC-M03-10, ACC-M03-11 |
| M03.9 | Integrazione retrocompatibile /chat | ACC-M03-13, ACC-M03-14 |
| M03.10 | Regressione, documentazione e chiusura | ACC-M03-15, ACC-M03-16 |

# 17. Definition of Done M03

- Tutti i 16 criteri di accettazione sono automatizzati o accompagnati da evidenza ripetibile.

- Migrazioni upgrade/downgrade sono verificate su database M02 e database vuoto.

- Retrieval ibrido migliora fixture lessicalmente differenti senza introdurre risultati sotto soglia.

- Contratti M01/M02 restano retrocompatibili e la suite completa è verde.

- README e stato progetto riflettono il comportamento effettivo, non quello pianificato.

- Il merge avviene solo dopo review e smoke locale del modello embedding configurato.

# 18. Decisioni rinviate

| Tema | Milestone futura |
| --- | --- |
| Database vettoriale dedicato | Valutare solo oltre i limiti misurati di SQLite |
| Modello embedding specializzato per codice | Dopo benchmark ripetibili |
| Knowledge graph | Non prima di una specifica autonoma |
| Conversazioni persistenti e auto-apprendimento | Milestone dedicata con conferma utente |
| Code generation/review/test generation strutturati | M04 |

# 19. Autorità documentale

Ordine di autorità per lo sviluppo M03: (1) questa specifica normativa; (2) ROADMAP.md per lo stato delle fasi; (3) README.md per l'uso operativo; (4) PROJECT_AUDIT.md per la storia delle incongruenze. I paper M01/M02 e il documento fondativo sono riferimenti storici e non possono sovrascrivere contratti già stabilizzati nel codice M02.
