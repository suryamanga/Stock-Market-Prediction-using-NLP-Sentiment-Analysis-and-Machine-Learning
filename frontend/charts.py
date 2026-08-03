import streamlit as st
import pandas as pd

try:
    import plotly.graph_objects as go
    HAS_PLOTLY = True
except ImportError:
    HAS_PLOTLY = False

def render_stock_chart(df: pd.DataFrame, ticker: str):
    """
    Renders an interactive stock price chart using Plotly if available, falling back to Streamlit line chart.
    """
    if df.empty:
        st.warning("No stock data available to display chart.")
        return

    if HAS_PLOTLY:
        fig = go.Figure()

        if 'Open' in df.columns and 'High' in df.columns and 'Low' in df.columns and 'Close' in df.columns:
            fig.add_trace(go.Candlestick(
                x=df['Date'] if 'Date' in df.columns else df.index,
                open=df['Open'],
                high=df['High'],
                low=df['Low'],
                close=df['Close'],
                name=f"{ticker} Candlestick"
            ))
        else:
            fig.add_trace(go.Scatter(
                x=df['Date'] if 'Date' in df.columns else df.index,
                y=df['Close'],
                mode='lines',
                name=f"{ticker} Close Price",
                line=dict(color='#2563EB', width=2)
            ))

        fig.update_layout(
            title=f"📈 {ticker} Stock Price Chart",
            xaxis_title="Date",
            yaxis_title="Price (USD)",
            template="plotly_white",
            margin=dict(l=20, r=20, t=50, b=20),
            height=450
        )

        st.plotly_chart(fig, use_container_width=True)
    else:
        st.subheader(f"📈 {ticker} Stock Price Chart")
        if 'Close' in df.columns:
            st.line_chart(df['Close'])
        else:
            st.line_chart(df)
