import requests

def fetch_stock_from_random_stock():
    url="https://api.freeapi.app/api/v1/public/stocks/stock/random"
    response=requests.get(url)
    data=response.json()
    # print(response)
    # print(data)
    if data["success"] and "data" in data:
        stock_data=data["data"]
        stock_symbol=stock_data["Symbol"]
        stock_marcap=stock_data["MarketCap"]
        return stock_symbol,stock_marcap
    else:
        raise Exception("Failed to fetch user data")
    
def main():
    try:
        Stocksymb,Stockmarcap=fetch_stock_from_random_stock()
        print(f"stock_symbol:{Stocksymb}\n stock_marcap:{Stockmarcap}")
    except Exception as e:
        print(str(e))

if __name__ =="__main__":
    main() 

# fetch_stock_from_random_stock()