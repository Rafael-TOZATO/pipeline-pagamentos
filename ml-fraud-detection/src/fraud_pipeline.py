"""Reusable pipeline for credit-card fraud classification."""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier

DATA_URL = "https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv"
TARGET = "Class"

def load_data(source=DATA_URL):
    df = pd.read_csv(source)
    required = {"Time", "Amount", TARGET}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Dataset missing required columns: {sorted(missing)}")
    return df

def prepare_features(df):
    if TARGET not in df:
        raise ValueError(f"Target column '{TARGET}' not found")
    data = df.copy()
    data["Amount_log"] = np.log1p(data["Amount"].clip(lower=0))
    X = data.drop(columns=[TARGET, "Amount"])
    y = data[TARGET].astype(int)
    return X, y

def build_models(y_train, random_state=42):
    negatives = int((y_train == 0).sum())
    positives = int((y_train == 1).sum())
    if positives == 0:
        raise ValueError("Training split contains no fraud observations.")
    logistic = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(class_weight="balanced", max_iter=2000,
                                     random_state=random_state))
    ])
    forest = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("model", RandomForestClassifier(n_estimators=150,
            class_weight="balanced_subsample", min_samples_leaf=2,
            n_jobs=-1, random_state=random_state))
    ])
    xgb = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("model", XGBClassifier(n_estimators=220, max_depth=4,
            learning_rate=0.05, subsample=0.9, colsample_bytree=0.9,
            reg_lambda=2.0, scale_pos_weight=negatives / positives,
            eval_metric="logloss", n_jobs=-1, random_state=random_state, tree_method='hist'))
    ])
    return {"Regressão Logística": logistic, "Random Forest": forest, "XGBoost": xgb}

def threshold_predictions(probabilities, threshold=0.30):
    if not 0 < threshold < 1:
        raise ValueError("threshold must be between 0 and 1.")
    return (np.asarray(probabilities) >= threshold).astype(int)
