import os
from binance.client import Client
from binance.exceptions import BinanceAPIException
from dotenv import load_dotenv
from .logging_config import logger

# Load environment variables from .env file
load_dotenv()

class BinanceFuturesClient:
    def __init__(self):
        """Initializes the Binance client targeting the Futures Testnet."""
        self.api_key = os.getenv("BINANCE_TESTNET_API_KEY")
        self.api_secret = os.getenv("BINANCE_TESTNET_API_SECRET")

        if not self.api_key or not self.api_secret:
            logger.error("API credentials missing. Please check your .env file.")
            raise ValueError("API Keys are missing.")

        try:
            # testnet=True forces the library to use the testnet base URLs
            self.client = Client(self.api_key, self.api_secret, testnet=True)
            logger.info("Successfully initialized Binance Futures Testnet client.")
        except Exception as e:
            logger.error(f"Failed to initialize client: {e}")
            raise