# 📈 Mini Financial Data Platform

## Features
- Stock data collection using yfinance
- Data cleaning and processing using Pandas
- REST API using FastAPI
- Visualization using Chart.js
- Custom metric: Volatility

## Setup Instructions

### Install dependencies
pip install -r requirements.txt

### Fetch stock data
python app/data_fetch.py

### Process data
python app/data_process.py

### Run backend
uvicorn app.main:app --reload

### Open frontend
Open frontend/index.html in browser

## API Endpoints
- /companies
- /data/{symbol}
- /summary/{symbol}
- /compare?symbol1=INFY&symbol2=TCS
## Custom Feature
- Volatility metric added to analyze stock risk