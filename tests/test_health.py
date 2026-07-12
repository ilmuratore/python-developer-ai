from fastapi.testclient import TestClient
from sqlalchemy.exc import SQLAlchemyError

from app.database import get_db
from app.main import app


def test_health_check_executes_database_probe(client: TestClient):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "project": "Python Developer AI Evolutivo",
        "milestone": "M02",
        "database": "connected",
    }


def test_health_check_reports_database_failure(client: TestClient):
    class UnavailableDatabase:
        def execute(self, _statement):
            raise SQLAlchemyError("database unavailable")

    app.dependency_overrides[get_db] = lambda: UnavailableDatabase()

    response = client.get("/health")

    assert response.status_code == 503
    assert response.json() == {
        "status": "error",
        "project": "Python Developer AI Evolutivo",
        "milestone": "M02",
        "database": "unavailable",
    }


def test_application_metadata_reflects_m02(client: TestClient):
    root_response = client.get("/")
    openapi = client.get("/openapi.json").json()

    assert root_response.json()["milestone"].startswith("M02")
    assert root_response.json()["version"] == "0.2.0"
    assert openapi["info"]["version"] == "0.2.0"
    assert openapi["info"]["description"].startswith("M02")
