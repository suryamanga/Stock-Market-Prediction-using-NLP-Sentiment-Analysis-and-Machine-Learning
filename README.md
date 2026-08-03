# 📊 Stock Prediction Project

A machine learning and NLP sentiment analysis application for stock price prediction based on news sentiment and historical price trends.

---

## 📁 Directory Structure

```text
Stock Prediction Project/
│
├── backend/
│   ├── app.py          # Flask REST API server
│   ├── config.py       # Configuration & environment loader
│   ├── stock_data.py   # Historical market data fetcher (yfinance)
│   ├── sentiment.py    # News fetcher & VADER sentiment analyzer
│   ├── features.py     # Feature engineering & preprocessing
│   ├── model.py        # ML Model definition, training & joblib persistence
│   └── predictor.py    # Prediction pipeline orchestrator
│
├── frontend/
│   ├── frontend.py     # Streamlit UI dashboard
│   ├── styles.css      # Custom styling stylesheet
│   └── charts.py       # Interactive Plotly stock charts
│
├── models/
│   └── stock_model.pkl # Trained Machine Learning model artifact
│
├── .env                # API Keys and Environment Variables
├── .gitignore          # Git exclusion rules
├── requirements.txt    # Python dependency specifications
└── README.md           # Project documentation
```

---

## ⚙️ Installation & Setup

1. **Clone the Repository & Navigate to Folder**:
   ```bash
   cd "Stock Prediction Project"
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**:
   Ensure `.env` contains your `NEWS_API_KEY`:
   ```env
   NEWS_API_KEY=your_news_api_key_here
   ```

---

## 🚀 How to Run

### Step 1: Start the Backend Flask API
Run the Flask server from the project root:
```bash
python backend/app.py
```
The API server will start on `http://127.0.0.1:5000`.

### Step 2: Start the Frontend Streamlit App
In a separate terminal, launch Streamlit:
```bash
streamlit run frontend/frontend.py
```
Open your browser at `http://localhost:8501`.
