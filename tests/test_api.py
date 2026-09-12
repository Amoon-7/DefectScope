"""Tests de l'API FastAPI (health check + contrat de /predict)."""

from fastapi.testclient import TestClient

from src.api.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_predict_requires_file():
    response = client.post("/predict")
    assert response.status_code == 422  # validation Pydantic/FastAPI
