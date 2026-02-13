import logging

logger = logging.getLogger("TradingBot")

def validate_trading_inputs(symbol, quantity, order_type, price=None):
    """
    Validates user input before sending to Binance API.
    Returns True if valid, raises ValueError otherwise.
    """
    # 1. Check Symbol format
    if not symbol.isalnum():
        raise ValueError(f"Invalid symbol format: {symbol}. Use 'BTCUSDT'.")

    # 2. Check Quantity
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")

    # 3. Check Limit Order logic
    if order_type.upper() == "LIMIT":
        if price is None or price <= 0:
            raise ValueError("Limit orders require a price greater than 0.")
    
    return True