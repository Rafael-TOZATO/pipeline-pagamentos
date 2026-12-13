"""End-to-end smoke test using a freshly trained model artifact."""
from pathlib import Path
import os
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient
from api.main import app

payload = {
    "transaction_id": "ci-smoke-001",
    "time": 1000,
    "amount": 25.0,
    "features": {f"V{i}": 0.0 for i in range(1, 29)},
}
api_key = os.environ["API_KEY"]

with TestClient(app) as client:
    health = client.get("/health")
    assert health.status_code == 200
    assert health.json()["model_loaded"] is True
    response = client.post(
        "/transactions/score",
        json=payload,
        headers={"X-API-Key": api_key},
    )
    assert response.status_code == 200, response.text
    result = response.json()
    assert 0.0 <= result["risk_score"] <= 1.0
    assert result["decision"] in {"approve", "review"}
    print("Inference smoke test passed:", result["risk_level"], result["decision"])
