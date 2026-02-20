# 🚀 Binance Futures Trading Bot (CLI)

![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue)
![Binance](https://img.shields.io/badge/Binance-Futures_Testnet-F3BA2F)

Welcome! 👋 Thanks for taking the time to review my application task.

This is a lightweight Python command-line application designed to execute trades on the Binance Futures Testnet (USDT-M). When designing this, my primary focus was on **clean architecture** (keeping the CLI parsing logic completely decoupled from the Binance API client) and **robust error handling** so the bot gracefully catches bad inputs and network hiccups.

## 🛠️ Tech Stack & Tools
* **Language:** Python 3.x
* **Core Library:** `python-binance` (handles request signing and API rate limits)
* **Environment Management:** `python-dotenv` (keeps API keys secure)
* **CLI Parser:** Python's built-in `argparse`

---

## ⚙️ Installation & Setup

**1. Clone the repository**
```bash
git clone https://github.com/yourusername/trading_bot.git
cd trading_bot
2. Set up a virtual environment (Recommended)

Bash
python -m venv venv

# On Mac/Linux:
source venv/bin/activate  

# On Windows:
venv\Scripts\activate
3. Install dependencies

Bash
pip install -r requirements.txt
4. Configure your credentials
Create a .env file in the root folder and add your testnet keys. (Note: A .gitignore file is included to prevent these from being pushed to GitHub).

Code snippet
BINANCE_TESTNET_API_KEY=your_testnet_api_key_here
BINANCE_TESTNET_API_SECRET=your_testnet_secret_key_here
💻 Usage & CLI Commands
The CLI structure is built as follows:
python cli.py --symbol <SYMBOL> --side <BUY/SELL> --type <MARKET/LIMIT/STOP> --quantity <QTY> [--price <PRICE>] [--stop-price <STOP_PRICE>]

Here are the specific commands you can use to test the bot:

⚡ Market Order (Buy instantly at current market price)

Bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
🎯 Limit Order (Buy at a specific target price)

Bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.01 --price 60000
🎁 Bonus Feature: Stop-Limit Order
I went ahead and implemented the bonus requirement to handle trigger prices! This command logic translates to: "If the price breaks out to $150,000, place a limit order at $150,100."

Bash
python cli.py --symbol BTCUSDT --side BUY --type STOP --quantity 0.01 --price 150100 --stop-price 150000
📝 Logging System
Every time a command is executed, a clean order summary is printed to the terminal. Behind the scenes, the bot/logging_config.py module records every API request, validation step, and exception to a trading_bot.log file in the root directory for debugging and auditing.

💡 Notes & API Quirks
API Keys: This bot assumes you are using keys generated specifically from the Futures Testnet (or the unified Binance Demo Trading dashboard). Spot testnet keys will be rejected.

URL Routing Override: Binance recently deprecated their standalone testnet UI. Because of this architectural shift, the python-binance library occasionally struggles to route testnet=True flags correctly for Futures. To guarantee execution, I explicitly hardcoded client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi' during client initialization.

Thanks again for reviewing my code. I look forward to discussing the implementation details with the team!