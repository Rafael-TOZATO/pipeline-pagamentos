"""Production training helpers shared with the notebook research module."""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline

DATA_URL = "https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv"
FEATURE_COLUMNS = ["Time", *[f"V{i}" for i in range(1, 29)], "Amount_log"]


def load_training_data(source: str = DATA_URL) -> pd.DataFrame:
    data = pd.read_csv(source)
    required = {"Time", "Amount", "Class", *[f"V{i}" for i in range(1, 29)]}
    missing = required.difference(data.columns)
    if missing:
        raise ValueError(f"Dataset missing required columns: {sorted(missing)}")
    data = data.copy()
    data["Amount_log"] = np.log1p(data["Amount"].clip(lower=0))
    return data


def build_training_pipeline(y_train: pd.Series) -> Pipeline:
    positives = int((y_train == 1).sum())
    if positives == 0:
        raise ValueError("Training data must contain fraud observations.")
    return Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("model", RandomForestClassifier(
            n_estimators=150,
            class_weight="balanced_subsample",
            min_samples_leaf=2,
            n_jobs=-1,
            random_state=42,
        )),
    ])
