from fastapi.testclient import TestClient


def test_concepts_crud(client: TestClient):
    payload = {
        "name": "Funzione",
        "domain": "Python",
        "definition": "Una funzione è un blocco di codice riutilizzabile definito con def.",
        "difficulty": "base",
        "related_concepts": ["parametro", "return", "scope"],
        "examples": ["def saluta():\n    print('Ciao')"],
        "common_errors": ["Confondere print e return"],
        "teaching_notes": ["Prima spiegare def, nome funzione e indentazione."],
    }

    create_response = client.post("/concepts", json=payload)

    assert create_response.status_code == 201

    created_concept = create_response.json()

    assert created_concept["id"] == 1
    assert created_concept["name"] == "Funzione"
    assert created_concept["domain"] == "Python"

    list_response = client.get("/concepts")

    assert list_response.status_code == 200
    assert len(list_response.json()) == 1

    read_response = client.get("/concepts/1")

    assert read_response.status_code == 200
    assert read_response.json()["name"] == "Funzione"

    update_response = client.put(
        "/concepts/1",
        json={
            "teaching_notes": [
                "Prima spiegare def, nome funzione e indentazione.",
                "Spiegare subito la differenza tra print e return.",
            ]
        },
    )

    assert update_response.status_code == 200

    updated_concept = update_response.json()

    assert len(updated_concept["teaching_notes"]) == 2
    assert "print e return" in updated_concept["teaching_notes"][1]

    delete_response = client.delete("/concepts/1")

    assert delete_response.status_code == 200
    assert delete_response.json()["message"] == "Concept deleted successfully"

    read_deleted_response = client.get("/concepts/1")

    assert read_deleted_response.status_code == 404
