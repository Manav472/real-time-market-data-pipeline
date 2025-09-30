import yfinance as yf
import pandas as pd

tickers = {"AAPL", "MSFT", "GOOG"}
data = {}

for ticker in tickers:
    df = yf.download(ticker, period="1y", interval="1d")
    df["Daily Return"] = df["Close"].pct_change()
    df["50D MA"] = df["Close"].rolling(50).mean()
    df["200D MA"] = df["Close"].rolling(200).mean()
    df["Ticker"] = ticker
    data[ticker] = df

final_df = pd.concat(data.values())
final_df.to_csv("data/market_data.csv")
