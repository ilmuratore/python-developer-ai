from app.services.intent_analyzer import IntentAnalyzer


def test_intent_analyzer_detects_write_code():
    assert (
        IntentAnalyzer().analyze("Crea una funzione Python che valida una email")
        == "write_code"
    )


def test_intent_analyzer_detects_debug_code():
    assert (
        IntentAnalyzer().analyze(
            "Questo errore cosa significa? TypeError: invalid operand"
        )
        == "debug_code"
    )


def test_intent_analyzer_detects_generate_tests():
    assert (
        IntentAnalyzer().analyze("Scrivi test pytest per questa funzione")
        == "generate_tests"
    )


def test_intent_analyzer_detects_review_code():
    assert (
        IntentAnalyzer().analyze("Rivedi questo codice, è scritto bene?")
        == "review_code"
    )


def test_intent_analyzer_detects_architecture_design():
    assert (
        IntentAnalyzer().analyze("Progetta l'architettura del sistema")
        == "design_architecture"
    )
