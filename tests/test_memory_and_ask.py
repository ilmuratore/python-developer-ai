from fastapi.testclient import TestClient


def seed_memory(client: TestClient):
    client.post(
        "/concepts",
        json={
            "name": "Funzione",
            "domain": "Python",
            "definition": (
                "Una funzione è un blocco di codice riutilizzabile definito con def."
            ),
            "difficulty": "base",
            "related_concepts": ["parametro", "return", "scope"],
            "examples": ["def saluta():\n    print('Ciao')"],
            "common_errors": ["Confondere print e return"],
            "teaching_notes": [
                "Prima spiegare def, nome funzione e indentazione.",
                "Spiegare subito la differenza tra print e return.",
            ],
        },
    )

    client.post(
        "/corrections",
        json={
            "type": "didactic",
            "target": "Funzione",
            "original_response": "Una funzione serve a stampare un risultato.",
            "correction": (
                "Una funzione può stampare, restituire un valore, "
                "fare entrambe le cose o nessuna."
            ),
            "rule_created": (
                "Quando spieghi le funzioni a principianti, "
                "distinguere sempre print da return."
            ),
        },
    )

    client.post(
        "/bug-memory",
        json={
            "error_type": "IndexError",
            "message": "list index out of range",
            "cause": "Si tenta di accedere a un indice che non esiste dentro una lista.",
            "solution": (
                "Controllare la lunghezza della lista con len() "
                "prima di accedere a un indice."
            ),
            "related_concepts": ["lista", "indice", "len"],
        },
    )

    client.post(
        "/code-memory",
        json={
            "language": "Python",
            "topic": "funzioni",
            "code": "def somma(a: int, b: int) -> int:\n    return a + b",
            "explanation": (
                "Funzione che riceve due numeri interi e restituisce la loro somma."
            ),
            "tests": [
                "assert somma(2, 3) == 5",
                "assert somma(-1, 1) == 0",
                "assert somma(0, 0) == 0",
            ],
            "validated": True,
        },
    )


def test_memory_overview(client: TestClient):
    seed_memory(client)

    response = client.get("/memory")

    assert response.status_code == 200

    data = response.json()

    assert data["counts"]["concepts"] == 1
    assert data["counts"]["corrections"] == 1
    assert data["counts"]["bug_memories"] == 1
    assert data["counts"]["code_memories"] == 1


def test_memory_search(client: TestClient):
    seed_memory(client)

    response = client.get("/memory/search?q=funzione")

    assert response.status_code == 200

    data = response.json()

    assert data["query"] == "funzione"
    assert data["results_count"]["concepts"] == 1
    assert data["results_count"]["corrections"] == 1
    assert data["results_count"]["code_memories"] == 1

    assert data["results"]["concepts"][0]["name"] == "Funzione"
    assert data["results"]["corrections"][0]["target"] == "Funzione"
    assert data["results"]["code_memories"][0]["topic"] == "funzioni"


def test_memory_search_without_results(client: TestClient):
    seed_memory(client)

    response = client.get("/memory/search?q=decoratore")

    assert response.status_code == 200

    data = response.json()

    assert data["results_count"]["concepts"] == 0
    assert data["results_count"]["corrections"] == 0
    assert data["results_count"]["bug_memories"] == 0
    assert data["results_count"]["code_memories"] == 0


def test_ask_with_memory(client: TestClient):
    seed_memory(client)

    response = client.post(
        "/ask",
        json={
            "question": "Cos'è una funzione in Python?",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "Funzione" in data["memory_used"]["concepts"]
    assert "funzioni" in data["memory_used"]["code_memories"]
    assert "Risposta base M01" in data["answer"]


def test_ask_without_memory(client: TestClient):
    response = client.post(
        "/ask",
        json={
            "question": "Cos'è un decoratore?",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["memory_used"]["concepts"] == []
    assert data["memory_used"]["corrections"] == []
    assert data["memory_used"]["bug_memories"] == []
    assert data["memory_used"]["code_memories"] == []
    assert "Non ho trovato memoria salvata" in data["answer"]
