import streamlit as st
import requests
import yfinance as yf

st.set_page_config(page_title="Stock Sentiment Predictor", page_icon="📈", layout="centered")

st.title("📊 ML Stock Sentiment Predictor")
st.markdown("Use the form below to analyze sentiment and see a predicted price movement for the selected stock.")

with st.form(key="analysis_form"):
    col1, col2 = st.columns(2)
    with col1:
        company = st.text_input("Company name", "Apple")
    with col2:
        ticker = st.text_input("Ticker symbol", "AAPL")

    submitted = st.form_submit_button("Analyze")

if submitted:
    url = f"http://127.0.0.1:5000/analyze?company={company}&ticker={ticker}"

    with st.spinner("Fetching sentiment and stock data..."):
        response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        st.markdown("## Results")

        metric_col1, metric_col2, metric_col3 = st.columns(3)
        metric_col1.metric("Current Price", f"${data.get('current_price', 0):,.2f}")
        metric_col2.metric("Predicted Price", f"${data.get('predicted_price', 0):,.2f}")
        metric_col3.metric("Movement", data.get('movement', 'N/A'))

        st.markdown("### Sentiment Scores")
        sentiment_col1, sentiment_col2, sentiment_col3 = st.columns(3)
        sentiment_col1.metric("News Sentiment", f"{data.get('news_sentiment', 0):.2f}")
        sentiment_col2.metric("Reddit Sentiment", f"{data.get('reddit_sentiment', 0):.2f}")
        sentiment_col3.metric("Overall Sentiment", f"{data.get('overall_sentiment', 0):.2f}")

        st.markdown("### Price Trend")
        try:
            stock = yf.Ticker(ticker)
            df = stock.history(period="1mo")
            if df.empty:
                st.warning("No stock history available for this ticker.")
            else:
                st.line_chart(df['Close'])
        except Exception as exc:
            st.error(f"Unable to load chart data: {exc}")

        with st.expander("Show raw API response"):
            st.json(data)
    else:
        st.error("API request failed. Check that the backend is running and the ticker/company inputs are valid.")