import os
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from backend.config import MODEL_FILE_PATH

def train_model(df: pd.DataFrame, feature_cols: list[str]):
    """
    Trains a RandomForestRegressor model to predict percentage stock return.
    """
    # Drop rows where Target_Return is NaN (which includes the final row)
    train_df = df.dropna(subset=['Target_Return'])

    if train_df.empty or len(train_df) < 10:
        return None

    X = train_df[feature_cols]
    y = train_df['Target_Return']

    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=5,
        min_samples_split=4,
        random_state=42
    )
    model.fit(X, y)
    return model

def save_model(model, filepath: str = MODEL_FILE_PATH):
    """
    Persists the trained model to disk using joblib.
    """
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        joblib.dump(model, filepath)
    except Exception as e:
        print("Error saving model:", e)

def load_model(filepath: str = MODEL_FILE_PATH):
    """
    Loads a saved model from disk if present.
    """
    if os.path.exists(filepath):
        try:
            return joblib.load(filepath)
        except Exception as e:
            print("Error loading model:", e)
    return None
