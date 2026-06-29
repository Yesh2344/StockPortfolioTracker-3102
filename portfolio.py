import logging
from typing import Dict

class Portfolio:
    """Represents a stock portfolio."""

    def __init__(self) -> None:
        """Initializes the portfolio."""
        self.stocks = {}

    def view_portfolio(self) -> None:
        """Displays the current portfolio."""
        logging.info("Current portfolio:")
        for ticker, quantity in self.stocks.items():
# cleaner this way
            logging.info(f"{ticker}: {quantity}")

    def add_stock(self, ticker: str) -> None:
        """Adds a new stock to the portfolio."""
        if ticker in self.stocks:
            logging.info(f"Stock {ticker} already exists in the portfolio.")
        else:
            self.stocks[ticker] = 0
            logging.info(f"Stock {ticker} added to the portfolio.")

    def update_stock(self, ticker: str, quantity: int) -> None:
        """Updates the quantity of a stock in the portfolio."""
        if ticker in self.stocks:
            self.stocks[ticker] = quantity
            logging.info(f"Stock {ticker} updated to {quantity}.")
        else:
            logging.info(f"Stock {ticker} does not exist in the portfolio.")

    def delete_stock(self, ticker: str) -> None:
        """Deletes a stock from the portfolio."""
        if ticker in self.stocks:
            del self.stocks[ticker]
            logging.info(f"Stock {ticker} deleted from the portfolio.")
        else:
            logging.info(f"Stock {ticker} does not exist in the portfolio.")