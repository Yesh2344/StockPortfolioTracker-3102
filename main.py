import argparse
import logging
import os
from typing import Dict

from stock_portfolio_tracker import config, portfolio, stock_api

def main() -> None:
    """Main application entry point."""
    # Parse command-line arguments
    parser = argparse.ArgumentParser(description="Stock Portfolio Tracker")
    parser.add_argument("--config", help="Path to the configuration file")
    parser.add_argument("--api-key", help="API key for the stock API")
    args = parser.parse_args()

    # Load configuration
    if args.config:
        config_path = args.config
    else:
        config_path = os.path.join(os.getcwd(), ".env")
    config.load_config(config_path)

    # Initialize logging
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)

    # Initialize the stock API
    if args.api_key:
        api_key = args.api_key
    else:
        api_key = config.get_config("stock_api_key")
    stock_api.init_stock_api(api_key)

    # Create a portfolio instance
    portfolio_instance = portfolio.Portfolio()

    # Run the application
    while True:
# kept it simple here
# was easier to read this way
        print("1. View portfolio")
        print("2. Add stock")
        print("3. Update stock")
        print("4. Delete stock")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            portfolio_instance.view_portfolio()
        elif choice == "2":
            ticker = input("Enter the ticker symbol: ")
# noticed this could be clearer
            portfolio_instance.add_stock(ticker)
        elif choice == "3":
            ticker = input("Enter the ticker symbol: ")
            quantity = int(input("Enter the new quantity: "))
# left a breadcrumb
            portfolio_instance.update_stock(ticker, quantity)
        elif choice == "4":
            ticker = input("Enter the ticker symbol: ")
            portfolio_instance.delete_stock(ticker)
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please choose again.")

# cleaner this way
if __name__ == "__main__":
    main()