import requests
import json

API_KEY = "QALRK5G27MA4QXOS"
BASE_URL = "https://www.alphavantage.co/query"

def fetch_stock_data(symbol):
    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": symbol,  
        "apikey": API_KEY
    }
    response = requests.get(BASE_URL, params=params)
    data = response.json()
    print(json.dumps(data, indent=4))  
    return data

fetch_stock_data("AAPL")
