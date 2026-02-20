from binance.exceptions import BinanceAPIException, BinanceRequestException
from .logging_config import logger

def place_order(client_wrapper, symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None):
    """
    Places an order on the Binance Futures Testnet.
    """
    logger.info(f"Preparing to place {order_type} {side} order for {quantity} {symbol}...")
    
    try:
        # Base parameters required for all order types
        order_params = {
            'symbol': symbol,
            'side': side,
            'type': order_type,
            'quantity': quantity
        }

        # Add specific parameters based on order type
        if order_type == 'LIMIT':
            order_params['price'] = price
            order_params['timeInForce'] = 'GTC'
            
        elif order_type == 'STOP':
            order_params['price'] = price
            order_params['stopPrice'] = stop_price
            order_params['timeInForce'] = 'GTC'

        # Execute the futures order
        response = client_wrapper.client.futures_create_order(**order_params)
        
        # Log success and return details
        logger.info(f"Order SUCCESS! Order ID: {response.get('orderId')}")
        logger.info(f"Status: {response.get('status')}, Executed Qty: {response.get('executedQty')}")
        
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e.status_code} - {e.message}")
    except BinanceRequestException as e:
        logger.error(f"Network/Request Error: {e}")
    except Exception as e:
        logger.error(f"Unexpected Error occurred: {e}")
    
    return None