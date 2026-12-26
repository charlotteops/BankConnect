from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "UP"


def test_get_existing_account():
    response = client.get("/api/v1/accounts/1001")

    assert response.status_code == 200
    assert response.json()["account_id"] == "1001"


def test_account_not_found():
    response = client.get("/api/v1/accounts/9999")

    assert response.status_code == 404