
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "UP"


def test_get_all_customers():
    response = client.get("/api/v1/customers")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_existing_customer():
    response = client.get("/api/v1/customers/C001")

    assert response.status_code == 200
    assert response.json()["customer_id"] == "C001"


def test_customer_not_found():
    response = client.get("/api/v1/customers/C999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Customer not found"
