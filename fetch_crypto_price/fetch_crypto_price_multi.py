
import requests

def fetch_prices(symbols=["bitcoin", "ethereum", "solana"], currency="usd"):
    ids = ",".join(symbols)
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={ids}&vs_currencies={currency}"
    response = requests.get(url)
    data = response.json()
    return {k: v[currency] for k, v in data.items()}

if __name__ == "__main__":
    print(fetch_prices())
