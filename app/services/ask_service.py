from sqlalchemy.orm import Session

from app.schemas.ask_schema import AskResponse, MemoryUsed
from app.services.text_memory_retriever import MemoryResults, TextMemoryRetriever


def _has_results(memory_results: MemoryResults) -> bool:
    return any(memory_results.values())


def _build_memory_used(memory_lists: MemoryResults) -> MemoryUsed:
    return MemoryUsed(
        concepts=[concept["name"] for concept in memory_lists["concepts"]],
        corrections=[
            f'{correction["target"]}: {correction["rule_created"]}'
            for correction in memory_lists["corrections"]
        ],
        lessons=[lesson["title"] for lesson in memory_lists["lessons"]],
        code_memories=[
            code_memory["topic"] for code_memory in memory_lists["code_memories"]
        ],
        bug_memories=[
            bug_memory["error_type"] for bug_memory in memory_lists["bug_memories"]
        ],
    )


def _compose_answer(question: str, memory_lists: MemoryResults) -> str:
    if not _has_results(memory_lists):
        return (
            "Non ho trovato memoria salvata collegata a questa domanda. "
            "Per ora posso solo rispondere usando la memoria persistente della M01. "
            "Puoi insegnarmi prima un concetto, una correzione, un bug o un esempio di codice."
        )

    answer_parts = [
        f"Domanda ricevuta: {question}",
        "",
        "Ho cercato nella memoria salvata e ho trovato questi elementi rilevanti.",
    ]

    concepts = memory_lists["concepts"]
    corrections = memory_lists["corrections"]
    lessons = memory_lists["lessons"]
    bug_memories = memory_lists["bug_memories"]
    code_memories = memory_lists["code_memories"]

    if concepts:
        answer_parts.extend(["", "Concetti trovati:"])
        for concept in concepts:
            answer_parts.append(
                f"- {concept['name']} ({concept['domain']}, "
                f"livello {concept['difficulty']}): {concept['definition']}"
            )
            if concept["teaching_notes"]:
                answer_parts.append(
                    f"  Note didattiche: {'; '.join(concept['teaching_notes'])}"
                )
            if concept["common_errors"]:
                answer_parts.append(
                    f"  Errori comuni: {'; '.join(concept['common_errors'])}"
                )

    if corrections:
        answer_parts.extend(["", "Correzioni/regole da rispettare:"])
        for correction in corrections:
            answer_parts.append(
                f"- Target {correction['target']}: {correction['rule_created']}"
            )

    if lessons:
        answer_parts.extend(["", "Lezioni collegate:"])
        for lesson in lessons:
            answer_parts.append(f"- {lesson['title']}: {lesson['content']}")

    if bug_memories:
        answer_parts.extend(["", "Bug/errori collegati:"])
        for bug_memory in bug_memories:
            answer_parts.append(
                f"- {bug_memory['error_type']}: {bug_memory['message']}. "
                f"Causa: {bug_memory['cause']} Soluzione: {bug_memory['solution']}"
            )

    if code_memories:
        answer_parts.extend(["", "Esempi di codice collegati:"])
        for code_memory in code_memories:
            answer_parts.append(
                f"- Topic {code_memory['topic']}: {code_memory['explanation']}"
            )
            answer_parts.append(f"  Codice:\n{code_memory['code']}")
            if code_memory["tests"]:
                answer_parts.append(
                    f"  Test associati: {'; '.join(code_memory['tests'])}"
                )

    answer_parts.extend(
        [
            "",
            "Risposta base M01: questa risposta è composta solo usando "
            "la memoria persistente salvata.",
        ]
    )
    return "\n".join(answer_parts)


def ask_question(db: Session, question: str) -> AskResponse:
    memory_lists = TextMemoryRetriever().retrieve(
        db=db,
        query=question,
        validated_code_only=True,
    )
    return AskResponse(
        answer=_compose_answer(question=question, memory_lists=memory_lists),
        memory_used=_build_memory_used(memory_lists),
    )
