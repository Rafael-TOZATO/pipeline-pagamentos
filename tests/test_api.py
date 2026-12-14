import numpy as np
import pytest
from fastapi.testclient import TestClient

import api.main as service

TEST_API_KEY = "test-only-api-key"


@pytest.fixture(autouse=True)
def configured_api_key(monkeypatch):
    monkeypatch.setenv("API_KEY", TEST_API_KEY)


class FakeModel:
    def predict_proba(self, frame):
        assert list(frame.columns) == service.FEATURE_COLUMNS
        return np.array([[0.8, 0.2]])


def sample_payload():
    return {
        "transaction_id": "test-001",
        "time": 1200,
        "amount": 49.90,
        "features": {f"V{i}": 0.01 for i in range(1, 29)},
    }


def auth_headers():
    return {"X-API-Key": TEST_API_KEY}


def test_transform_amount_and_features():
    frame = service.to_frame(service.TransactionInput(**sample_payload()))
    assert frame.shape == (1, 30)
    assert np.isclose(frame.loc[0, "Amount_log"], np.log1p(49.90))


def test_score_response(monkeypatch):
    monkeypatch.setattr(service, "_model", FakeModel())
    response = TestClient(service.app).post(
        "/transactions/score", json=sample_payload(), headers=auth_headers()
    )
    assert response.status_code == 200
    body = response.json()
    assert body["decision"] == "approve"
    assert body["risk_score"] == 0.2


def test_scoring_rejects_missing_api_key(monkeypatch):
    monkeypatch.setattr(service, "_model", FakeModel())
    response = TestClient(service.app).post("/transactions/score", json=sample_payload())
    assert response.status_code == 401


def test_scoring_rejects_invalid_api_key(monkeypatch):
    monkeypatch.setattr(service, "_model", FakeModel())
    response = TestClient(service.app).post(
        "/transactions/score",
        json=sample_payload(),
        headers={"X-API-Key": "wrong-key"},
    )
    assert response.status_code == 401


def test_scoring_fails_closed_without_configured_key(monkeypatch):
    monkeypatch.delenv("API_KEY")
    response = TestClient(service.app).post(
        "/transactions/score", json=sample_payload(), headers=auth_headers()
    )
    assert response.status_code == 503


def test_invalid_feature_set(monkeypatch):
    monkeypatch.setattr(service, "_model", FakeModel())
    payload = sample_payload()
    payload["features"].pop("V28")
    response = TestClient(service.app).post(
        "/transactions/score", json=payload, headers=auth_headers()
    )
    assert response.status_code == 422


def test_batch_scoring(monkeypatch):
    monkeypatch.setattr(service, "_model", FakeModel())
    response = TestClient(service.app).post(
        "/transactions/batch-score",
        json={"transactions": [sample_payload()]},
        headers=auth_headers(),
    )
    assert response.status_code == 200
    assert response.json()["count"] == 1


def test_batch_scoring_requires_api_key(monkeypatch):
    monkeypatch.setattr(service, "_model", FakeModel())
    response = TestClient(service.app).post(
        "/transactions/batch-score", json={"transactions": [sample_payload()]}
    )
    assert response.status_code == 401


def test_health_is_public(monkeypatch):
    response = TestClient(service.app).get("/health")
    assert response.status_code == 200


def test_model_unavailable(monkeypatch):
    monkeypatch.setattr(service, "_model", None)
    response = TestClient(service.app).post(
        "/transactions/score", json=sample_payload(), headers=auth_headers()
    )
    assert response.status_code == 503


def test_openapi_exposes_direct_api_key_header():
    schema = TestClient(service.app).get("/openapi.json")
    assert schema.status_code == 200
    paths = schema.json()["paths"]
    for endpoint in ("/transactions/score", "/transactions/batch-score"):
        parameters = paths[endpoint]["post"].get("parameters", [])
        assert any(
            item.get("name") == "X-API-Key" and item.get("in") == "header"
            for item in parameters
        )


def test_root_and_health_are_public():
    client = TestClient(service.app)
    assert client.get("/").status_code == 200
    health = client.get("/health")
    assert health.status_code == 200
    assert "model_loaded" in health.json()
