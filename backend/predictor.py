import pandas as pd
from backend.stock_data import get_stock_data
from backend.sentiment import get_news, analyze_sentiment
from backend.features import prepare_features
from backend.model import train_model, save_model
from backend.config import MODEL_FILE_PATH

def predict_return(model, latest_features: pd.DataFrame) -> float:
    """
    Predicts expected next-day percentage return given latest technical & sentiment features.
    """
    pred_return = model.predict(latest_features)
    return float(pred_return[0])

def run_pipeline(company: str, ticker: str) -> dict:
    """
    Orchestrates news sentiment, technical indicator calculation, model training, and return prediction.
    """
    # 1. Fetch news and compute sentiment
    news = get_news(company)
    news_sentiment = analyze_sentiment(news)

    # 2. Fetch stock data (6mo period to ensure enough technical indicator history)
    df = get_stock_data(ticker, period="6mo")
    if df.empty:
        return {"error": f"Invalid ticker or no data found for '{ticker}'"}

    # 3. Prepare features & technical indicators
    processed_df, feature_cols = prepare_features(df, news_sentiment)
    if processed_df.empty or len(processed_df) < 15:
        return {"error": "Not enough historical stock data to compute technical indicators"}

    # 4. Train RandomForest model & persist artifact
    model = train_model(processed_df, feature_cols)
    if model is None:
        return {"error": "Failed to train prediction model"}

    save_model(model, MODEL_FILE_PATH)

    # 5. Extract latest row for inference
    latest_features = processed_df[feature_cols].iloc[[-1]]
    last_price = float(processed_df['Close'].iloc[-1])

    # Predict return purely using trained ML model
    pred_return = predict_return(model, latest_features)

    raw_predicted_price = last_price * (1.0 + pred_return)
    raw_predicted_price = max(0.01, raw_predicted_price)  # Ensure non-negative price

    curr_p = round(last_price, 2)
    pred_p = round(raw_predicted_price, 2)
    return_pct = round(((pred_p - curr_p) / curr_p) * 100, 2)

    if pred_p > curr_p:
        movement = "UP 📈"
    elif pred_p < curr_p:
        movement = "DOWN 📉"
    else:
        movement = "NEUTRAL ⚖️"

    return {
        "news_sentiment": news_sentiment,
        "overall_sentiment": news_sentiment,
        "current_price": curr_p,
        "predicted_price": pred_p,
        "predicted_return_pct": return_pct,
        "movement": movement
    }
