"""Train and persist the fraud scoring model from the public benchmark dataset."""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import sys

import joblib
import pandas as pd
from sklearn.metrics import average_precision_score, classification_report, roc_auc_score
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from ml_fraud_pipeline import build_training_pipeline, FEATURE_COLUMNS, load_training_data


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="artifacts/fraud_model.joblib")
    parser.add_argument("--sample-frac", type=float, default=1.0)
    args = parser.parse_args()

    data = load_training_data()
    if args.sample_frac < 1:
        data = data.sample(frac=args.sample_frac, random_state=42)
    X = data[FEATURE_COLUMNS]
    y = data["Class"].astype(int)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, stratify=y, random_state=42
    )
    model = build_training_pipeline(y_train)
    model.fit(X_train, y_train)
    probabilities = model.predict_proba(X_test)[:, 1]
    threshold = float(os.getenv("FRAUD_THRESHOLD", "0.30"))
    predictions = (probabilities >= threshold).astype(int)

    print("Average precision:", round(average_precision_score(y_test, probabilities), 6))
    print("ROC-AUC:", round(roc_auc_score(y_test, probabilities), 6))
    print(classification_report(y_test, predictions, zero_division=0))

    output = ROOT / args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, output)
    print(f"Model saved to {output}")


if __name__ == "__main__":
    main()
