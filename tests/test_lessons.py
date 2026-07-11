from fastapi.testclient import TestClient


def test_lessons_create_list_read_and_not_found(client: TestClient):
    concept_response = client.post(
        "/concepts",
        json={
            "name": "Funzione",
            "domain": "Python",
            "definition": "Blocco di codice riutilizzabile definito con def.",
            "difficulty": "base",
        },
    )
    assert concept_response.status_code == 201
    concept_id = concept_response.json()["id"]

    payload = {
        "title": "Introduzione alle funzioni",
        "concept_id": concept_id,
        "content": "Una funzione è un blocco di codice riutilizzabile.",
        "level": "base",
    }

    create_response = client.post("/lessons", json=payload)
    assert create_response.status_code == 201
    created = create_response.json()
    assert created["id"] == 1
    assert created["concept_id"] == concept_id
    assert created["title"] == payload["title"]

    list_response = client.get("/lessons")
    assert list_response.status_code == 200
    assert list_response.json() == [created]

    read_response = client.get("/lessons/1")
    assert read_response.status_code == 200
    assert read_response.json() == created

    missing_response = client.get("/lessons/999")
    assert missing_response.status_code == 404
    assert missing_response.json()["detail"] == "Lesson not found"
