from fastapi.testclient import TestClient


def test_health_check(client: TestClient):
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "ok"
    assert data["project"] == "Python Developer AI Evolutivo"
    assert data["milestone"] == "M01"
    assert data["database"] == "connected"
