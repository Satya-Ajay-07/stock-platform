import yfinance as yf
import pandas as pd
import os

os.makedirs("data", exist_ok=True)

def fetch_stock(symbol):
    df = yf.download(f"{symbol}.NS", period="6mo")
    df.reset_index(inplace=True)
    df.to_csv(f"data/{symbol.lower()}.csv", index=False)

if __name__ == "__main__":
    stocks = ["INFY", "TCS", "RELIANCE"]

    for stock in stocks:
        fetch_stock(stock)

    print("Data downloaded successfully!")