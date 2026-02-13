import argparse
from bot.client import BinanceFuturesClient
from bot.logging_config import setup_logging

logger = setup_logging()

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True, help="e.g., BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")
    parser.add_argument("--api_key", required=True)
    parser.add_argument("--api_secret", required=True)

    args = parser.parse_args()

    if args.type == "LIMIT" and args.price is None:
        logger.error("Price is required for LIMIT orders.")
        return

    bot = BinanceFuturesClient(args.api_key, args.api_secret)
    
    logger.info(f"Placing {args.type} {args.side} order for {args.quantity} {args.symbol}")
    
    try:
        res = bot.place_order(args.symbol, args.side, args.type, args.quantity, args.price)
        logger.info(f"SUCCESS: OrderID: {res['orderId']} | Status: {res['status']} | AvgPrice: {res.get('avgPrice', 'N/A')}")
        print(f"\n--- Order Summary ---\nID: {res['orderId']}\nStatus: {res['status']}\nPrice: {res.get('avgPrice', 'Market')}")
    except Exception as e:
        logger.error(f"FAILURE: {str(e)}")

if __name__ == "__main__":
    main()