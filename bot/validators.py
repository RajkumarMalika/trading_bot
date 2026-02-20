def validate_side(side: str) -> str:
    """Ensures the side is either BUY or SELL."""
    side = side.upper()
    if side not in ['BUY', 'SELL']:
        raise ValueError(f"Invalid side: {side}. Must be 'BUY' or 'SELL'.")
    return side

def validate_order_type(order_type: str) -> str:
    """Ensures the order type is MARKET, LIMIT, or STOP."""
    order_type = order_type.upper()
    if order_type not in ['MARKET', 'LIMIT', 'STOP']:
        raise ValueError(f"Invalid order type: {order_type}. Must be 'MARKET', 'LIMIT', or 'STOP'.")
    return order_type

def validate_prices(order_type: str, price: float, stop_price: float):
    """Validates the presence of required prices based on the order type."""
    if order_type in ['LIMIT', 'STOP'] and price is None:
        raise ValueError(f"A --price must be specified for {order_type} orders.")
    
    if order_type == 'STOP' and stop_price is None:
        raise ValueError("A --stop-price must be specified for STOP (Stop-Limit) orders.")
        
    if price is not None and price <= 0:
        raise ValueError("Price must be greater than zero.")
        
    if stop_price is not None and stop_price <= 0:
        raise ValueError("Stop price must be greater than zero.")