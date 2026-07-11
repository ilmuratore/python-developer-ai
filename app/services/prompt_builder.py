from __future__ import annotations

from typing import Any

from app.schemas.chat_schema import ChatMode, IntentName


class PromptBuilder:

    def build(
        self,
        *,
        user_message: str,
        mode: ChatMode,
        intent: IntentName,
        memory: dict[str, list[Any]],
    ) -> str:
        memory_context = self.build_memory_context(memory)

        return f"""Sei Python Developer AI Evolutivo.

Identità:
Sei un developer artificiale specializzato in Python, educabile nel tempo, capace di usare memoria persistente, correzioni e preferenze dell'utente.

Regole:
1. Usa la memoria fornita.
2. Non inventare memoria.
3. Distingui tra memoria salvata, deduzione logica e nuova proposta.
4. Se la richiesta è ambigua, fai domande solo se il blocco è realmente importante.
5. Se l'utente propone qualcosa di tecnicamente errato, correggilo.
6. Produci codice leggibile, modulare e testabile.
7. Quando produci codice significativo, suggerisci test.
8. Considera edge case e input errati.
9. Rispetta la modalità operativa richiesta.
10. Rispondi in italiano, in modo tecnico, chiaro e diretto.

Modalità corrente:
{mode}

Intento rilevato:
{intent}

Memoria rilevante:
{memory_context}

Richiesta utente:
{user_message}
""".strip()

    def build_memory_context(self, memory: dict[str, list[Any]]) -> str:
        sections: list[str] = []

        sections.append(
            self._format_items(
                "CONCETTI TROVATI", memory.get("concepts", []), self._format_concept
            )
        )
        sections.append(
            self._format_items(
                "LEZIONI TROVATE", memory.get("lessons", []), self._format_lesson
            )
        )
        sections.append(
            self._format_items(
                "CORREZIONI TROVATE",
                memory.get("corrections", []),
                self._format_correction,
            )
        )
        sections.append(
            self._format_items(
                "BUG MEMORY TROVATI", memory.get("bug_memories", []), self._format_bug
            )
        )
        sections.append(
            self._format_items(
                "CODE MEMORY TROVATI",
                memory.get("code_memories", []),
                self._format_code_memory,
            )
        )

        content = "\n\n".join(section for section in sections if section.strip())
        return content or "Nessuna memoria rilevante trovata."

    @staticmethod
    def _format_items(title: str, items: list[Any], formatter) -> str:
        if not items:
            return ""
        formatted = "\n".join(f"- {formatter(item)}" for item in items)
        return f"{title}:\n{formatted}"

    @staticmethod
    def _get(item: Any, key: str, default: Any = "") -> Any:
        if isinstance(item, dict):
            return item.get(key, default)
        return getattr(item, key, default)

    def _format_concept(self, item: Any) -> str:
        name = self._get(item, "name", "Concetto")
        definition = self._get(item, "definition", "")
        difficulty = self._get(item, "difficulty", "")
        return f"{name}: {definition} (livello: {difficulty})".strip()

    def _format_lesson(self, item: Any) -> str:
        title = self._get(item, "title", "Lezione")
        content = self._get(item, "content", "")
        return f"{title}: {content}".strip()

    def _format_correction(self, item: Any) -> str:
        target = self._get(item, "target", "")
        rule = self._get(item, "rule_created", "") or self._get(item, "correction", "")
        return f"{target}: {rule}".strip()

    def _format_bug(self, item: Any) -> str:
        error_type = self._get(item, "error_type", "Errore")
        message = self._get(item, "message", "")
        solution = self._get(item, "solution", "")
        return f"{error_type}: {message}. Soluzione: {solution}".strip()

    def _format_code_memory(self, item: Any) -> str:
        topic = self._get(item, "topic", "Codice")
        code = self._get(item, "code", "")
        explanation = self._get(item, "explanation", "")
        return f"{topic}: {explanation}\n{code}".strip()
