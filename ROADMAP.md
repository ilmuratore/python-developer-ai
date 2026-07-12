# Roadmap operativa

Questa roadmap traduce l'audit di `PROJECT_AUDIT.md` in una sequenza di lavoro eseguibile.

## Principio di avanzamento

Ogni fase deve essere chiusa con:

- requisiti e contratto aggiornati;
- test automatici passanti;
- controlli Ruff e Black passanti;
- README coerente con il comportamento reale;
- commit dedicato e verificabile.

## 1. Sicurezza e baseline Git - completata

- [x] Creare la repository remota `ilmuratore/python-developer-ai`.
- [x] Configurare `origin` su `https://github.com/ilmuratore/python-developer-ai.git`.
- [x] Escludere `.env`, database locali, cache e artefatti di runtime.
- [x] Usare `main` come branch iniziale.
- [x] Installare GitHub CLI (`gh`).
- [x] Autenticare GitHub CLI con `gh auth login`.
- [x] Verificare lo scope del primo commit.
- [x] Creare il commit di baseline.
- [x] Pubblicare `main` sulla repository remota.
- [x] Verificare che `.env` e `memory.db` non siano presenti su GitHub.

## 2. Chiusura formale M01 - completata

- [x] Implementare `LessonService`.
- [x] Implementare e registrare le route Lessons.
- [x] Aggiungere test Lessons.
- [x] Completare i test di Correction, Bug Memory e Code Memory.
- [x] Decidere update/delete per tutti i tipi di memoria.
- [x] Allineare struttura progetto, endpoint e stato M01 nel README.
- [x] Portare pytest, Ruff e Black a esito positivo.
- [x] Dichiarare M01 completata con criteri verificabili.

## 3. Stabilizzazione M02

- [x] Unificare la ricerca testuale in un solo Memory Retriever.
- [x] Usare lo stesso retriever in `/memory/search`, `/ask` e `/chat`.
- [x] Escludere dal prompt le Code Memory non validate.
- [x] Rendere tipizzato e normativo il contratto `ChatResponse`.
- [x] Allineare metadata e health alla milestone reale.
- [x] Dichiarare M02 single-turn e rinviare la persistenza conversazionale.
- [x] Dichiarare `learn_concept` e `save_correction` classificativi e non persistenti in M02.
- [x] Rendere operative e distinte le modalità del PromptBuilder.
- [x] Rimuovere promesse non supportate su preferenze e decisioni persistenti.
- [x] Caricare automaticamente `.env` preservando la precedenza del processo e dei profili.
- [x] Completare la gestione degli errori del LocalLLMClient.
- [x] Aggiungere test di integrazione tra `/chat` e memoria reale.
- [x] Eseguire e registrare uno smoke test con LM Studio.
- [x] Aggiornare README e rimuovere la patch M02 obsoleta.
- [x] Portare pytest, Ruff e Black a esito positivo.
- [x] Dichiarare M02 completata con criteri verificabili.

## 4. Normalizzazione della specifica M03 - completata

- [x] Convertire e ripulire la specifica Markdown M03 dai residui di markup.
- [x] Definire un contratto M03 compatibile con `ChatResponse` M02.
- [x] Definire lo score della ricerca testuale.
- [x] Definire normalizzazione, pesi, soglia e `top_k` globale.
- [x] Definire deduplica e comportamento quando manca uno dei due canali.
- [x] Definire il testo canonico da incorporare per ciascun tipo di memoria.
- [x] Definire metadati e versionamento degli embedding.
- [x] Scegliere e documentare la strategia di migrazione del database.
- [x] Trasformare i criteri M03 in test di accettazione tracciabili.
- [x] Approvare il documento M03 come specifica normativa.

## 5. Implementazione M03

- [ ] M03.1 - configurazione e dipendenze embedding.
- [ ] M03.2 - `EmbeddingService`.
- [ ] M03.3 - modello e migrazione `MemoryEmbedding`.
- [ ] M03.4 - `SemanticMemoryService`.
- [ ] M03.5 - reindicizzazione completa.
- [ ] M03.6 - `VectorSearchService`.
- [ ] M03.7 - endpoint semantic search e status.
- [ ] M03.8 - `HybridMemoryRetriever`.
- [ ] M03.9 - integrazione con `/chat` e PromptBuilder.
- [ ] M03.10 - test, README e verifica di accettazione.

## 6. Chiusura M03

- [ ] Verificare tutti i criteri di completamento M03.
- [ ] Verificare retrocompatibilità M01/M02.
- [ ] Verificare qualità del retrieval con fixture ripetibili.
- [ ] Verificare limiti del prompt e prestazioni locali.
- [ ] Portare pytest, Ruff e Black a esito positivo.
- [ ] Aggiornare README e stato progetto.
- [ ] Creare tag/versione M03.

## 7. Sviluppo successivo

Solo dopo la chiusura M03:

- definire la specifica M04;
- distinguere le capacità generiche del LLM dai sottosistemi applicativi;
- pianificare il salvataggio conversazionale con estrazione, conferma, validazione e deduplica;
- pianificare code generation, test generation e code review strutturati.
