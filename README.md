# Binance Futures Trading Bot

A Python-based CLI tool to interact with the Binance Futures Testnet. Built for the Anything.ai Internship task.

## Features
- **Market & Limit Orders:** Supports core trading functions on USDT-M Futures.
- **Input Validation:** Robust checks for symbols, quantities, and notional values.
- **Structured Logging:** All activities and API responses are logged to `trading_bot.log`.

## Setup
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the bot:
   ```bash
   python3 cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01 --api_key YOUR_KEY --api_secret YOUR_SECRET
