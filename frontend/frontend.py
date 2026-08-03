import streamlit as st
import requests
import yfinance as yf
import os
import sys

# Ensure current frontend folder and parent project root are in sys.path
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

try:
    from charts import render_stock_chart
except ModuleNotFoundError:
    from frontend.charts import render_stock_chart

st.set_page_config(
    page_title="Stock Sentiment Predictor",
    page_icon="📈",
    layout="wide"
)

# Load CSS Styles
css_path = os.path.join(os.path.dirname(__file__), "styles.css")
if os.path.exists(css_path):
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.title("📊 ML Stock Sentiment Predictor")

def get_sentiment_label(score: float) -> str:
    if score > 0.05:
        return "Positive 🟢"
    elif score < -0.05:
        return "Negative 🔴"
    else:
        return "Neutral ⚪"

# Sidebar Quick Select
with st.sidebar:
    st.header("📌 Quick Select")
    option = st.selectbox("Choose Stock", ["Custom", "AAPL", "TSLA", "MSFT", "NVDA", "GOOGL"])

col_comp, col_tick = st.columns(2)

if option != "Custom":
    company_input = option
    ticker_input = option
else:
    company_input = col_comp.text_input("Company", "Apple")
    ticker_input = col_tick.text_input("Ticker", "AAPL")

# Analyze Action
if st.button("🚀 Analyze Stock"):
    url = f"http://127.0.0.1:5000/analyze?company={company_input}&ticker={ticker_input}"

    with st.spinner("Analyzing Sentiment & Stock Market Data..."):
        try:
            response = requests.get(url, timeout=15)

            if response.status_code == 200:
                data = response.json()

                if "error" in data:
                    st.error(f"Error: {data['error']}")
                else:
                    st.markdown("---")

                    # Price Metrics
                    ret_pct = data.get("predicted_return_pct", 0.0)
                    if ret_pct > 0:
                        delta_str = f"+{ret_pct:.2f}%"
                    elif ret_pct < 0:
                        delta_str = f"{ret_pct:.2f}%"
                    else:
                        delta_str = "0.00%"

                    m_col1, m_col2, m_col3 = st.columns(3)
                    m_col1.metric("💰 Current Price", f"${data['current_price']:.2f}")
                    m_col2.metric("🔮 Predicted Price", f"${data['predicted_price']:.2f}", delta=delta_str)
                    m_col3.metric("📈 Movement", data["movement"])

                    st.markdown("---")

                    # Sentiment Analysis Section
                    st.subheader("📊 Sentiment Analysis Results")
                    sentiment_score = data.get("overall_sentiment", 0.0)
                    sentiment_label = get_sentiment_label(sentiment_score)

                    s_col1, s_col2 = st.columns(2)
                    s_col1.metric("Sentiment Score", f"{sentiment_score:.3f}")
                    s_col2.metric("Sentiment Type", sentiment_label)

                    if sentiment_score > 0.05:
                        st.success("Market Sentiment is Positive 📈")
                    elif sentiment_score < -0.05:
                        st.error("Market Sentiment is Negative 📉")
                    else:
                        st.info("Market Sentiment is Neutral ⚖️")

                    # Stock Chart Section
                    st.markdown("---")
                    st.subheader("📉 Stock Price History")
                    stock = yf.Ticker(ticker_input)
                    df_chart = stock.history(period="1mo")
                    if not df_chart.empty:
                        df_chart.reset_index(inplace=True)
                        render_stock_chart(df_chart, ticker_input)
                    else:
                        st.warning("No historical data available for chart rendering.")

            else:
                error_msg = response.json().get("error", "API returned non-200 status code")
                st.error(f"API Error ({response.status_code}): {error_msg}")

        except requests.exceptions.ConnectionError:
            st.error("Cannot connect to Flask Backend. Please make sure `python backend/app.py` is running on port 5000.")
        except Exception as e:
            st.error(f"Unexpected Error: {e}")
