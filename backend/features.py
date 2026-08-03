import pandas as pd
import numpy as np

FEATURE_COLUMNS = ['Return_1d', 'SMA_5_Ratio', 'SMA_20_Ratio', 'Volatility_5', 'Sentiment']

def prepare_features(df: pd.DataFrame, sentiment: float) -> tuple[pd.DataFrame, list[str]]:
    """
    Constructs technical indicators (SMA ratios, Volatility, Momentum) and daily target return.
    Returns processed DataFrame and list of feature column names.
    """
    if df.empty or 'Close' not in df.columns or len(df) < 25:
        return pd.DataFrame(), FEATURE_COLUMNS

    processed_df = df.copy()

    # 1. Calculate Daily Returns
    processed_df['Return_1d'] = processed_df['Close'].pct_change()

    # 2. Moving Averages & Ratios
    sma_5 = processed_df['Close'].rolling(window=5).mean()
    sma_20 = processed_df['Close'].rolling(window=20).mean()

    processed_df['SMA_5_Ratio'] = (processed_df['Close'] - sma_5) / sma_5
    processed_df['SMA_20_Ratio'] = (processed_df['Close'] - sma_20) / sma_20

    # 3. Volatility
    processed_df['Volatility_5'] = processed_df['Return_1d'].rolling(window=5).std().fillna(0)

    # 4. Sentiment Feature
    processed_df['Sentiment'] = float(sentiment)

    # 5. Target Return (Next Day Return: (Close_{t+1} - Close_t) / Close_t)
    processed_df['Target_Return'] = processed_df['Return_1d'].shift(-1)

    # Drop NaNs created by rolling windows and shift
    processed_df = processed_df.dropna(subset=['Return_1d', 'SMA_5_Ratio', 'SMA_20_Ratio'])

    return processed_df, FEATURE_COLUMNS
