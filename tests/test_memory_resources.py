from fastapi.testclient import TestClient


def test_corrections_create_list_read_and_filter(client: TestClient):
    payload = {
        "type": "didactic",
        "target": "Funzione",
        "original_response": "Una funzione stampa sempre un risultato.",
        "correction": "Una funzione può restituire un valore senza stamparlo.",
        "rule_created": "Distinguere sempre print e return.",
    }

    create_response = client.post("/corrections", json=payload)
    assert create_response.status_code == 201
    created = create_response.json()

    list_response = client.get("/corrections")
    assert list_response.status_code == 200
    assert list_response.json() == [created]

    filter_response = client.get("/corrections?target=funzione")
    assert filter_response.status_code == 200
    assert filter_response.json() == [created]

    read_response = client.get(f"/corrections/{created['id']}")
    assert read_response.status_code == 200
    assert read_response.json() == created

    assert client.get("/corrections/999").status_code == 404


def test_bug_memory_create_list_read_and_not_found(client: TestClient):
    payload = {
        "error_type": "IndexError",
        "message": "list index out of range",
        "cause": "Accesso a un indice inesistente.",
        "solution": "Controllare la lunghezza della lista.",
        "related_concepts": ["lista", "indice"],
    }

    create_response = client.post("/bug-memory", json=payload)
    assert create_response.status_code == 201
    created = create_response.json()

    list_response = client.get("/bug-memory")
    assert list_response.status_code == 200
    assert list_response.json() == [created]

    read_response = client.get(f"/bug-memory/{created['id']}")
    assert read_response.status_code == 200
    assert read_response.json() == created

    assert client.get("/bug-memory/999").status_code == 404


def test_code_memory_create_list_read_and_not_found(client: TestClient):
    payload = {
        "language": "Python",
        "topic": "funzioni",
        "code": "def somma(a, b):\n    return a + b",
        "explanation": "Restituisce la somma di due valori.",
        "tests": ["assert somma(2, 3) == 5"],
        "validated": True,
    }

    create_response = client.post("/code-memory", json=payload)
    assert create_response.status_code == 201
    created = create_response.json()

    list_response = client.get("/code-memory")
    assert list_response.status_code == 200
    assert list_response.json() == [created]

    read_response = client.get(f"/code-memory/{created['id']}")
    assert read_response.status_code == 200
    assert read_response.json() == created

    assert client.get("/code-memory/999").status_code == 404
