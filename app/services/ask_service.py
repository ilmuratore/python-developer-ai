import re

from sqlalchemy.orm import Session

from app.schemas.ask_schema import AskResponse, MemoryUsed
from app.services.memory_service import search_memory


STOP_WORDS = {
    "cos",
    "cosa",
    "che",
    "chi",
    "come",
    "quando",
    "dove",
    "perché",
    "perche",
    "spiega",
    "spiegami",
    "dimmi",
    "fammi",
    "una",
    "uno",
    "un",
    "il",
    "lo",
    "la",
    "i",
    "gli",
    "le",
    "di",
    "a",
    "da",
    "in",
    "con",
    "su",
    "per",
    "tra",
    "fra",
    "è",
    "e",
    "o",
    "python",
}


def _extract_keywords(question: str) -> list[str]:
    words = re.findall(r"[a-zA-ZÀ-ÿ_][a-zA-ZÀ-ÿ0-9_]*", question.lower())

    keywords = []

    for word in words:
        cleaned_word = word.strip()

        if len(cleaned_word) < 3:
            continue

        if cleaned_word in STOP_WORDS:
            continue

        if cleaned_word not in keywords:
            keywords.append(cleaned_word)

    return keywords


def _empty_memory_results() -> dict:
    return {
        "concepts": {},
        "corrections": {},
        "lessons": {},
        "bug_memories": {},
        "code_memories": {},
    }


def _merge_memory_results(memory_results: dict, search_result: dict) -> None:
    for concept in search_result["results"]["concepts"]:
        memory_results["concepts"][concept["id"]] = concept

    for correction in search_result["results"]["corrections"]:
        memory_results["corrections"][correction["id"]] = correction

    for lesson in search_result["results"]["lessons"]:
        memory_results["lessons"][lesson["id"]] = lesson

    for bug_memory in search_result["results"]["bug_memories"]:
        memory_results["bug_memories"][bug_memory["id"]] = bug_memory

    for code_memory in search_result["results"]["code_memories"]:
        memory_results["code_memories"][code_memory["id"]] = code_memory


def _to_lists(memory_results: dict) -> dict:
    return {
        "concepts": list(memory_results["concepts"].values()),
        "corrections": list(memory_results["corrections"].values()),
        "lessons": list(memory_results["lessons"].values()),
        "bug_memories": list(memory_results["bug_memories"].values()),
        "code_memories": list(memory_results["code_memories"].values()),
    }


def _has_results(memory_results: dict) -> bool:
    return any(
        len(items) > 0
        for items in memory_results.values()
    )


def _build_memory_used(memory_lists: dict) -> MemoryUsed:
    return MemoryUsed(
        concepts=[
            concept["name"]
            for concept in memory_lists["concepts"]
        ],
        corrections=[
            f'{correction["target"]}: {correction["rule_created"]}'
            for correction in memory_lists["corrections"]
        ],
        lessons=[
            lesson["title"]
            for lesson in memory_lists["lessons"]
        ],
        code_memories=[
            code_memory["topic"]
            for code_memory in memory_lists["code_memories"]
        ],
        bug_memories=[
            bug_memory["error_type"]
            for bug_memory in memory_lists["bug_memories"]
        ],
    )


def _compose_answer(question: str, memory_lists: dict) -> str:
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
        answer_parts.append("")
        answer_parts.append("Concetti trovati:")

        for concept in concepts:
            answer_parts.append(
                f"- {concept['name']} ({concept['domain']}, livello {concept['difficulty']}): "
                f"{concept['definition']}"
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
        answer_parts.append("")
        answer_parts.append("Correzioni/regole da rispettare:")

        for correction in corrections:
            answer_parts.append(
                f"- Target {correction['target']}: {correction['rule_created']}"
            )

    if lessons:
        answer_parts.append("")
        answer_parts.append("Lezioni collegate:")

        for lesson in lessons:
            answer_parts.append(
                f"- {lesson['title']}: {lesson['content']}"
            )

    if bug_memories:
        answer_parts.append("")
        answer_parts.append("Bug/errori collegati:")

        for bug_memory in bug_memories:
            answer_parts.append(
                f"- {bug_memory['error_type']}: {bug_memory['message']}. "
                f"Causa: {bug_memory['cause']} "
                f"Soluzione: {bug_memory['solution']}"
            )

    if code_memories:
        answer_parts.append("")
        answer_parts.append("Esempi di codice collegati:")

        for code_memory in code_memories:
            answer_parts.append(
                f"- Topic {code_memory['topic']}: {code_memory['explanation']}"
            )
            answer_parts.append(
                f"  Codice:\n{code_memory['code']}"
            )

            if code_memory["tests"]:
                answer_parts.append(
                    f"  Test associati: {'; '.join(code_memory['tests'])}"
                )

    answer_parts.append("")
    answer_parts.append(
        "Risposta base M01: questa risposta è composta solo usando la memoria persistente salvata."
    )

    return "\n".join(answer_parts)


def ask_question(db: Session, question: str) -> AskResponse:
    keywords = _extract_keywords(question)

    memory_results = _empty_memory_results()

    if not keywords:
        keywords = [question]

    for keyword in keywords:
        search_result = search_memory(
            db=db,
            query=keyword,
        )

        _merge_memory_results(
            memory_results=memory_results,
            search_result=search_result,
        )

    memory_lists = _to_lists(memory_results)

    answer = _compose_answer(
        question=question,
        memory_lists=memory_lists,
    )

    memory_used = _build_memory_used(memory_lists)

    return AskResponse(
        answer=answer,
        memory_used=memory_used,
    )