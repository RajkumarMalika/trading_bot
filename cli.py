import argparse
import sys

from bot.logging_config import logger
from bot.validators import validate_side, validate_order_type, validate_prices
from bot.client import BinanceFuturesClient
from bot.orders import place_order

def main():
    parser = argparse.ArgumentParser(description="CLI for placing orders on Binance Futures Testnet (USDT-M).")
    
    parser.add_argument('--symbol', type=str, required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument('--side', type=str, required=True, help="Order side: BUY or SELL")
    parser.add_argument('--type', type=str, required=True, dest='order_type', help="Order type: MARKET, LIMIT, or STOP")
    parser.add_argument('--quantity', type=float, required=True, help="Amount to trade (e.g., 0.01)")
    parser.add_argument('--price', type=float, help="Price for LIMIT and STOP orders")
    parser.add_argument('--stop-price', type=float, help="Trigger price for STOP (Stop-Limit) orders")

    args = parser.parse_args()

    try:
        # Validate Inputs
        symbol = args.symbol.upper()
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        validate_prices(order_type, args.price, args.stop_price)

        # Display Summary
        print("\n" + "="*30)
        print("   ORDER REQUEST SUMMARY")
        print("="*30)
        print(f"Symbol     : {symbol}")
        print(f"Side       : {side}")
        print(f"Type       : {order_type}")
        print(f"Quantity   : {args.quantity}")
        print(f"Price      : {args.price if args.price else 'N/A'}")
        print(f"Stop Price : {args.stop_price if args.stop_price else 'N/A'}")
        print("="*30 + "\n")

        # Initialize and Execute
        client_wrapper = BinanceFuturesClient()
        place_order(
            client_wrapper=client_wrapper,
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=args.quantity,
            price=args.price,
            stop_price=args.stop_price
        )

    except ValueError as ve:
        logger.error(f"Input Validation Error: {ve}")
        print(f"[X] VALIDATION ERROR: {ve}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Unexpected Application Error: {e}")
        print(f"[X] SYSTEM ERROR: An unexpected error occurred. Check trading_bot.log for details.")
        sys.exit(1)

if __name__ == "__main__":
    main()