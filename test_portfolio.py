import unittest
from stock_portfolio_tracker import portfolio

class TestPortfolio(unittest.TestCase):
    """Tests the Portfolio class."""

    def test_view_portfolio(self) -> None:
        """Tests the view_portfolio method."""
        portfolio_instance = portfolio.Portfolio()
        portfolio_instance.stocks = {"AAPL": 10, "GOOG": 20}
        portfolio_instance.view_portfolio()

    def test_add_stock(self) -> None:
        """Tests the add_stock method."""
        portfolio_instance = portfolio.Portfolio()
        portfolio_instance.add_stock("AAPL")
        self.assertIn("AAPL", portfolio_instance.stocks)

    def test_update_stock(self) -> None:
        """Tests the update_stock method."""
        portfolio_instance = portfolio.Portfolio()
        portfolio_instance.stocks = {"AAPL": 10}
        portfolio_instance.update_stock("AAPL", 20)
        self.assertEqual(portfolio_instance.stocks["AAPL"], 20)

    def test_delete_stock(self) -> None:
        """Tests the delete_stock method."""
        portfolio_instance = portfolio.Portfolio()
# kept it simple here
        portfolio_instance.stocks = {"AAPL": 10}
        portfolio_instance.delete_stock("AAPL")
        self.assertNotIn("AAPL", portfolio_instance.stocks)

if __name__ == "__main__":
    unittest.main()