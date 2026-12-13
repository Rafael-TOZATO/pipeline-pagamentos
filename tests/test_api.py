import numpy as np
import pandas as pd
from fastapi.testclient import TestClient

import api.main as service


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


def test_transform_amount_and_features():
    frame = service.to_frame(service.TransactionInput(**sample_payload()))
    assert frame.shape == (1, 30)
    assert np.isclose(frame.loc[0, "Amount_log"], np.log1p(49.90))


def test_score_response(monkeypatch):
    monkeypatch.setattr(service, "_model", FakeModel())
    client = TestClient(service.app)
    response = client.post("/transactions/score", json=sample_payload())
    assert response.status_code == 200
    body = response.json()
    assert body["decision"] == "approve"
    assert body["risk_score"] == 0.2


def test_invalid_feature_set(monkeypatch):
    monkeypatch.setattr(service, "_model", FakeModel())
    payload = sample_payload()
    payload["features"].pop("V28")
    client = TestClient(service.app)
    response = client.post("/transactions/score", json=payload)
    assert response.status_code == 422


def test_batch_scoring(monkeypatch):
    monkeypatch.setattr(service, "_model", FakeModel())
    client = TestClient(service.app)
    response = client.post("/transactions/batch-score", json={"transactions": [sample_payload()]})
    assert response.status_code == 200
    assert response.json()["count"] == 1


def test_model_unavailable(monkeypatch):
    monkeypatch.setattr(service, "_model", None)
    client = TestClient(service.app)
    response = client.post("/transactions/score", json=sample_payload())
    assert response.status_code == 503
