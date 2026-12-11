import numpy as np
import pandas as pd
from src.fraud_pipeline import prepare_features, threshold_predictions

def test_prepare_features():
    df = pd.DataFrame({"Time":[1.0,2.0],"Amount":[0.0,9.0],
                       "V1":[0.1,0.2],"Class":[0,1]})
    X, y = prepare_features(df)
    assert "Class" not in X.columns
    assert "Amount" not in X.columns
    assert "Amount_log" in X.columns
    assert y.tolist() == [0,1]
    assert np.isclose(X.loc[1,"Amount_log"], np.log1p(9.0))

def test_threshold_predictions():
    assert threshold_predictions([0.2,0.3,0.8],0.3).tolist() == [0,1,1]
