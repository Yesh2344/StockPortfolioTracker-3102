import logging
import requests
from typing import Dict

class StockAPI:
    """Represents a stock API."""

    def __init__(self) -> None:
        """Initializes the stock API."""
        self.api_key = None

    def init_stock_api(self, api_key: str) -> None:
        """Initializes the stock API with an API key."""
        self.api_key = api_key

    def get_stock_data(self, ticker: str) -> Dict[str, str]:
        """Retrieves stock data for a given ticker symbol."""
        url = f"https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={ticker}&apikey={self.api_key}"
        response = requests.get(url)
        data = response.json()
        return data

def init_stock_api(api_key: str) -> StockAPI:
    """Initializes the stock API with an API key."""
    stock_api = StockAPI()
    stock_api.init_stock_api(api_key)
    return stock_api