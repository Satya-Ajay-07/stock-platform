import pandas as pd
import os

def process_stock(symbol):
    path = f"data/{symbol.lower()}.csv"

    # Check if file exists
    if not os.path.exists(path):
        print(f"❌ File not found for {symbol}")
        return

    # Load data
    df = pd.read_csv(path)

    # -----------------------------
    # 🧹 DATA CLEANING
    # -----------------------------

    # Convert Date column
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    # Convert numeric columns (IMPORTANT FIX)
    numeric_cols = ["Open", "High", "Low", "Close", "Volume"]

    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Remove rows with missing values
    df.dropna(inplace=True)

    # Sort by date (important for rolling calculations)
    df.sort_values(by="Date", inplace=True)

    # -----------------------------
    # 📊 METRICS CALCULATION
    # -----------------------------

    # Daily Return
    df["Daily Return"] = (df["Close"] - df["Open"]) / df["Open"]

    # 7-day Moving Average
    df["7MA"] = df["Close"].rolling(window=7).mean()

    # 52-week High & Low (approx using available data)
    df["52W High"] = df["Close"].rolling(window=252).max()
    df["52W Low"] = df["Close"].rolling(window=252).min()

    # -----------------------------
    # ⭐ CUSTOM METRIC (IMPORTANT)
    # -----------------------------

    # Volatility (7-day std deviation)
    df["Volatility"] = df["Close"].rolling(window=7).std()

    # -----------------------------
    # 💾 SAVE CLEAN DATA
    # -----------------------------

    df.to_csv(path, index=False)

    print(f"✅ Processed: {symbol}")

if __name__ == "__main__":
    stocks = ["INFY", "TCS", "RELIANCE"]

    for stock in stocks:
        process_stock(stock)

    print("🎉 All stocks processed successfully!")