from app.schemas.chat_schema import IntentName


class IntentAnalyzer:

    def analyze(self, message: str) -> IntentName:
        text = message.lower().strip()

        if any(
            keyword in text
            for keyword in [
                "ricorda che",
                "salva questa",
                "registra questa",
                "correzione:",
            ]
        ):
            return "save_correction"

        if any(
            keyword in text
            for keyword in ["ti insegno", "impara", "nuovo concetto", "devi sapere che"]
        ):
            return "learn_concept"

        if any(
            keyword in text
            for keyword in [
                "progetta l'architettura",
                "progetta architettura",
                "architettura del sistema",
                "decisione architetturale",
                "design del sistema",
            ]
        ):
            return "design_architecture"

        if any(
            keyword in text
            for keyword in [
                "pytest",
                "scrivi test",
                "genera test",
                "testa",
                "edge case",
            ]
        ):
            return "generate_tests"

        if any(
            keyword in text
            for keyword in [
                "traceback",
                "stack trace",
                "errore",
                "bug",
                "non funziona",
                "typeerror",
                "valueerror",
                "indexerror",
                "keyerror",
                "attributeerror",
            ]
        ):
            return "debug_code"

        if any(
            keyword in text
            for keyword in [
                "review",
                "rivedi",
                "revisiona",
                "refactor",
                "codice scritto bene",
                "qualità",
            ]
        ):
            return "review_code"

        if any(
            keyword in text
            for keyword in [
                "spiega questo codice",
                "analizza questo codice",
                "cosa fa questo codice",
            ]
        ):
            return "explain_code"

        if any(
            keyword in text
            for keyword in [
                "crea una funzione",
                "scrivi una funzione",
                "genera codice",
                "implementa",
                "crea uno script",
                "crea una api",
                "endpoint",
            ]
        ):
            return "write_code"

        if any(
            keyword in text
            for keyword in [
                "spiegami",
                "cos'è",
                "cosa è",
                "differenza",
                "come funziona",
                "perché",
            ]
        ):
            return "ask_question"

        return "unknown"
