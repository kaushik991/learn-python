import requests
import json

API_KEY="QALRK5G27MA4QXOS"
BASE_URL='https://www.alphavantage.co/query?function=TIME_SERIES_MONTHLY&symbol=IBM&apikey=demo'

response=requests.get(BASE_URL)
data=response.json()
print(data)