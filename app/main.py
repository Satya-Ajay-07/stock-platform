from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import os

app = FastAPI(
    title="Stock Data API 📈",
    description="Mini financial data platform built for internship",
    version="1.0.0"
)

# -----------------------------
# 🌐 CORS (IMPORTANT for frontend)
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# 📌 CONFIG
# -----------------------------
DATA_PATH = "data"
STOCKS = ["INFY", "TCS", "RELIANCE"]


# -----------------------------
# 🧠 HELPER FUNCTION
# -----------------------------
def load_stock(symbol: str):
    file_path = os.path.join(DATA_PATH, f"{symbol.lower()}.csv")

    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Stock data not found")

    df = pd.read_csv(file_path)

    if df.empty:
        raise HTTPException(status_code=500, detail="Data file is empty")

    return df


# -----------------------------
# 🏠 HOME
# -----------------------------
@app.get("/")
def home():
    return {
        "message": "🚀 Stock API is running",
        "available_endpoints": [
            "/companies",
            "/data/{symbol}",
            "/summary/{symbol}",
            "/compare?symbol1=INFY&symbol2=TCS"
        ]
    }


# -----------------------------
# 📋 COMPANIES
# -----------------------------
@app.get("/companies")
def get_companies():
    return {
        "count": len(STOCKS),
        "companies": STOCKS
    }


# -----------------------------
# 📊 LAST 30 DAYS DATA
# -----------------------------
@app.get("/data/{symbol}")
def get_data(symbol: str):
    symbol = symbol.upper()

    if symbol not in STOCKS:
        raise HTTPException(status_code=400, detail="Invalid stock symbol")

    df = load_stock(symbol)

    data = df.tail(30)

    return {
        "symbol": symbol,
        "records": data.to_dict(orient="records")
    }


# -----------------------------
# 📈 SUMMARY
# -----------------------------
@app.get("/summary/{symbol}")
def summary(symbol: str):
    symbol = symbol.upper()

    if symbol not in STOCKS:
        raise HTTPException(status_code=400, detail="Invalid stock symbol")

    df = load_stock(symbol)

    return {
        "symbol": symbol,
        "52_week_high": float(df["Close"].max()),
        "52_week_low": float(df["Close"].min()),
        "average_close": float(df["Close"].mean())
    }


# -----------------------------
# ⚖️ COMPARE TWO STOCKS
# -----------------------------
@app.get("/compare")
def compare(symbol1: str, symbol2: str):
    symbol1 = symbol1.upper()
    symbol2 = symbol2.upper()

    if symbol1 not in STOCKS or symbol2 not in STOCKS:
        raise HTTPException(status_code=400, detail="Invalid stock symbols")

    df1 = load_stock(symbol1)
    df2 = load_stock(symbol2)

    return {
        "comparison": f"{symbol1} vs {symbol2}",
        symbol1: df1["Close"].tail(30).tolist(),
        symbol2: df2["Close"].tail(30).tolist()
    }   