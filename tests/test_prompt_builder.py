import pytest

from app.services.prompt_builder import PromptBuilder


def test_prompt_builder_contains_user_message():
    prompt = PromptBuilder().build(
        user_message="Spiegami le funzioni",
        mode="tutor",
        intent="ask_question",
        memory={
            "concepts": [],
            "lessons": [],
            "corrections": [],
            "bug_memories": [],
            "code_memories": [],
        },
    )

    assert "Spiegami le funzioni" in prompt
    assert "Modalità corrente" in prompt
    assert "tutor" in prompt


def test_prompt_builder_contains_memory():
    prompt = PromptBuilder().build(
        user_message="Cos'è una funzione?",
        mode="tutor",
        intent="ask_question",
        memory={
            "concepts": [
                {
                    "name": "Funzione",
                    "definition": "Blocco di codice riutilizzabile definito con def.",
                    "difficulty": "base",
                }
            ],
            "lessons": [],
            "corrections": [
                {
                    "target": "Funzione",
                    "rule_created": "Distinguere sempre print e return.",
                }
            ],
            "bug_memories": [],
            "code_memories": [],
        },
    )

    assert "Funzione" in prompt
    assert "Blocco di codice riutilizzabile" in prompt
    assert "Distinguere sempre print e return" in prompt
    assert "Non inventare memoria" in prompt


@pytest.mark.parametrize(
    ("mode", "distinct_instruction"),
    [
        ("student", "formulare e verificare"),
        ("tutor", "Spiega per passi"),
        ("developer", "implementazioni Python leggibili"),
        ("tester", "casi nominali, edge case"),
        ("debugger", "isola la causa radice"),
        ("reviewer", "Ordina i rilievi per impatto"),
        ("architect", "componenti, responsabilità, confini"),
    ],
)
def test_prompt_builder_applies_distinct_mode_strategy(mode, distinct_instruction):
    prompt = PromptBuilder().build(
        user_message="Richiesta",
        mode=mode,
        intent="unknown",
        memory={},
    )

    assert distinct_instruction in prompt
    assert "preferenze dell'utente" not in prompt
    assert "Non inventare memoria, preferenze o decisioni progettuali" in prompt
