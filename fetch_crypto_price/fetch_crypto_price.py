
import requests

def fetch_crypto_price(symbol="bitcoin"):
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={symbol}&vs_currencies=usd"
    response = requests.get(url)
    data = response.json()
    return data.get(symbol, {}).get("usd", None)

if __name__ == "__main__":
    print("BTC price:", fetch_crypto_price())
