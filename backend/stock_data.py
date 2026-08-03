import yfinance as yf
import pandas as pd

def get_stock_data(ticker: str, period: str = "6mo") -> pd.DataFrame:
    """
    Fetches historical stock price data for a given ticker symbol.
    """
    try:
        stock = yf.Ticker(ticker)
        df = stock.history(period=period)
        df.reset_index(inplace=True)
        return df
    except Exception as e:
        print(f"Stock Data API Error for ticker '{ticker}':", e)
        return pd.DataFrame()
