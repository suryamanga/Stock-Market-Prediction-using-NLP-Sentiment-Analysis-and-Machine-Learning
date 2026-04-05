from flask import Flask, request, jsonify
from flask.cli import load_dotenv
import requests
import pandas as pd
import numpy as np
import yfinance as yf
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from sklearn.linear_model import LinearRegression
import os
from dotenv import load_dotenv
app = Flask(__name__)
analyzer = SentimentIntensityAnalyzer()
load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")
RAPID_API_KEY = os.getenv("RAPID_API_KEY")
print("NEWS:", NEWS_API_KEY)
print("REDDIT:", RAPID_API_KEY)
# -----------------------------
# 🔹 Get News
# -----------------------------
def get_news(company):
    try:
        url = f"https://newsapi.org/v2/everything?q={company}&apiKey={NEWS_API_KEY}"
        headers = {"User-Agent": "Mozilla/5.0"}

        response = requests.get(url, headers=headers, timeout=10)
        data = response.json()

        return [item["title"] for item in data.get("articles", [])]

    except Exception as e:
        print("News API Error:", e)
        return []
# -----------------------------
# 🔹 Get Reddit
# -----------------------------
def get_reddit(company):
    try:
        url = f"https://reddit34.p.rapidapi.com/search?query={company}"
        headers = {
            "x-rapidapi-key": RAPID_API_KEY,
            "x-rapidapi-host": "reddit34.p.rapidapi.com"
        }
        response = requests.get(url, headers=headers, timeout=10)
        data = response.json()
        return [post.get("title", "") for post in data.get("data", [])]
    except Exception as e:
        print("Reddit API Error:", e)
        return []
    
    headers = {
        "x-rapidapi-key": RAPID_API_KEY,
        "x-rapidapi-host": "reddit34.p.rapidapi.com"
    }

    response = requests.get(url, headers=headers).json()
    
    return [post.get("title", "") for post in response.get("data", [])]

# -----------------------------
# 🔹 Sentiment
# -----------------------------
def analyze_sentiment(texts):
    scores = []
    for text in texts:
        score = analyzer.polarity_scores(text)
        scores.append(score['compound'])
    return np.mean(scores) if scores else 0
    

# -----------------------------
# 🔹 Stock Data
# -----------------------------
def get_stock_data(ticker):
    stock = yf.Ticker(ticker)
    df = stock.history(period="6mo")
    df.reset_index(inplace=True)
    return df

# -----------------------------
# 🔹 ML Model Training
# -----------------------------
def train_model(df, sentiment):
    df['Prev_Close'] = df['Close'].shift(1)
    df['Sentiment'] = sentiment

    df = df.dropna()

    X = df[['Prev_Close', 'Sentiment']]
    y = df['Close']

    model = LinearRegression()
    model.fit(X, y)

    return model, df

# -----------------------------
# 🔹 Prediction
# -----------------------------
def predict_price(model, last_price, sentiment):
    pred = model.predict([[last_price, sentiment]])
    return float(pred[0])

# -----------------------------
# 🔹 API Endpoint
# -----------------------------
@app.route('/analyze', methods=['GET'])
def analyze():
    company = request.args.get('company')
    ticker = request.args.get('ticker')

    news = get_news(company)
    reddit = []
    news_sentiment = analyze_sentiment(news)
    reddit_sentiment = analyze_sentiment(reddit)

    total_sentiment = (news_sentiment + reddit_sentiment) / 2

    df = get_stock_data(ticker)

    model, df = train_model(df, total_sentiment)

    last_price = df['Close'].iloc[-1]
    predicted_price = predict_price(model, last_price, total_sentiment)

    movement = "UP 📈" if predicted_price > last_price else "DOWN 📉"

    return jsonify({
        "news_sentiment": news_sentiment,
        "reddit_sentiment": reddit_sentiment,
        "overall_sentiment": total_sentiment,
        "current_price": float(last_price),
        "predicted_price": predicted_price,
        "movement": movement
    })

if __name__ == '__main__':
    app.run(debug=True)
   