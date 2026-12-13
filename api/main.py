"""HTTP inference service for the payment fraud detection project."""
# Production verification trigger: deployment health and unauthenticated access are checked by CI.
from __future__ import annotations

import hmac
import os
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
from fastapi import Depends, FastAPI, Header, HTTPException, Request, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field, model_validator

APP_VERSION = "1.1.0"
MODEL_PATH = Path(os.getenv("MODEL_PATH", "artifacts/fraud_model.joblib"))
FEATURE_COLUMNS = ["Time", *[f"V{i}" for i in range(1, 29)], "Amount_log"]

app = FastAPI(
    title="Real-Time Payment Fraud Detection API",
    description="API de pontuação de risco transacional baseada em Machine Learning.",
    version=APP_VERSION,
    contact={"name": "Rafael Ornelas Tozato"},
    license_info={"name": "Proprietary API service"},
)

_model: Any | None = None


class TransactionInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    transaction_id: str | None = Field(default=None, max_length=128)
    time: float = Field(ge=0, description="Tempo relativo em segundos, conforme a base/modelo.")
    amount: float = Field(ge=0, description="Valor da transação.")
    features: dict[str, float] = Field(
        description="Componentes anonimizados V1 a V28 exigidos pelo modelo."
    )

    @model_validator(mode="after")
    def validate_features(self):
        expected = {f"V{i}" for i in range(1, 29)}
        received = set(self.features)
        if received != expected:
            missing = sorted(expected - received)
            extra = sorted(received - expected)
            raise ValueError(f"features deve conter exatamente V1..V28; ausentes={missing}; extras={extra}")
        if not all(np.isfinite(value) for value in self.features.values()):
            raise ValueError("Todos os componentes devem ser números finitos.")
        if not np.isfinite(self.time) or not np.isfinite(self.amount):
            raise ValueError("time e amount devem ser números finitos.")
        return self


class BatchInput(BaseModel):
    transactions: list[TransactionInput] = Field(min_length=1, max_length=100)


def load_model():
    global _model
    if MODEL_PATH.is_file():
        _model = joblib.load(MODEL_PATH)


@app.on_event("startup")
def startup():
    load_model()


def require_api_key(
    api_key: str | None = Header(default=None, alias="X-API-Key"),
):
    expected = os.getenv("API_KEY")
    if not expected:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="API authentication is not configured.",
        )
    if not api_key or not hmac.compare_digest(api_key, expected):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key.",
            headers={"WWW-Authenticate": "ApiKey"},
        )


def get_model():
    if _model is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Modelo não disponível. Execute o treinamento e configure MODEL_PATH.",
        )
    return _model


def to_frame(transaction: TransactionInput) -> pd.DataFrame:
    row = {
        "Time": transaction.time,
        **transaction.features,
        "Amount_log": float(np.log1p(transaction.amount)),
    }
    return pd.DataFrame([[row[column] for column in FEATURE_COLUMNS]], columns=FEATURE_COLUMNS)


def score(transaction: TransactionInput, model: Any) -> dict[str, Any]:
    frame = to_frame(transaction)
    probabilities = model.predict_proba(frame)[0]
    fraud_probability = float(probabilities[1])
    threshold = float(os.getenv("FRAUD_THRESHOLD", "0.30"))
    is_fraud = fraud_probability >= threshold
    return {
        "transaction_id": transaction.transaction_id,
        "risk_score": round(fraud_probability, 6),
        "risk_level": "high" if fraud_probability >= 0.70 else "medium" if is_fraud else "low",
        "decision": "review" if is_fraud else "approve",
        "threshold": threshold,
        "model_version": APP_VERSION,
        "disclaimer": "Resultado probabilístico; não substitui regras operacionais, revisão humana ou validação do modelo no domínio de produção.",
    }


@app.get("/", tags=["System"])
def root():
    return {"name": app.title, "version": APP_VERSION, "docs": "/docs", "health": "/health"}


@app.get("/health", tags=["System"])
def health():
    return {"status": "ok", "model_loaded": _model is not None, "version": APP_VERSION}


@app.post("/transactions/score", tags=["Fraud scoring"], dependencies=[Depends(require_api_key)])
def score_transaction(payload: TransactionInput, model=Depends(get_model)):
    return score(payload, model)


@app.post("/transactions/batch-score", tags=["Fraud scoring"], dependencies=[Depends(require_api_key)])
def score_batch(payload: BatchInput, model=Depends(get_model)):
    return {"count": len(payload.transactions), "results": [score(item, model) for item in payload.transactions]}


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    return JSONResponse(status_code=500, content={"detail": "Internal server error."})
