import os
from dotenv import load_dotenv
from binance.client import Client
from binance.exceptions import BinanceAPIException

# Load the keys from your .env file
load_dotenv()

api_key = os.getenv("BINANCE_TESTNET_API_KEY")
api_secret = os.getenv("BINANCE_TESTNET_API_SECRET")

print("--- Key Format Check ---")
print(f"API Key loaded. Length: {len(api_key) if api_key else 0}")
print(f"API Secret loaded. Length: {len(api_secret) if api_secret else 0}")

if not api_key or not api_secret:
    print("ERROR: Keys not found in .env file.")
    exit()

# Initialize the testnet client
client = Client(api_key, api_secret, testnet=True)

print("\n--- Testing Spot Sandbox (testnet.binance.vision) ---")
try:
    client.get_account()
    print("[✓] SUCCESS: Your keys are valid for the SPOT testnet.")
except BinanceAPIException as e:
    print(f"[X] FAILED: {e}")

print("\n--- Testing Futures Sandbox (testnet.binancefuture.com) ---")
try:
    client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'
    client.futures_account()
    print("[✓] SUCCESS: Your keys are valid for the FUTURES testnet.")
except BinanceAPIException as e:
    print(f"[X] FAILED: {e}")