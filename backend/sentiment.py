import requests
import numpy as np
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from backend.config import NEWS_API_KEY

analyzer = SentimentIntensityAnalyzer()

def get_news(company: str) -> list:
    """
    Fetches news article headlines for a company name using NewsAPI.
    """
    if not NEWS_API_KEY:
        print("Warning: NEWS_API_KEY is not set in environment.")
        return []

    try:
        url = f"https://newsapi.org/v2/everything?q={company}&apiKey={NEWS_API_KEY}"
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=10)
        data = response.json()
        return [item["title"] for item in data.get("articles", []) if "title" in item]
    except Exception as e:
        print(f"News API Error for company '{company}':", e)
        return []

def analyze_sentiment(texts: list) -> float:
    """
    Computes compound sentiment score using VADER Sentiment Analyzer.
    """
    if not texts:
        return 0.0

    scores = []
    for text in texts:
        if text:
            score = analyzer.polarity_scores(text)
            scores.append(score['compound'])

    return float(np.mean(scores)) if scores else 0.0
