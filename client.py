import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException

class BinanceTestnetClient:
    def __init__(self, api_key, api_secret):
        # Setting testnet=True points python-binance to the Testnet environment instead of live markets
        self.client = Client(api_key, api_secret, testnet=True)
        logging.info("Binance Testnet Client Initialized.")

    def place_order(self, symbol, side, order_type, quantity, price=None):
        try:
            symbol = symbol.upper()
            side = side.upper()
            order_type = order_type.upper()
            
            logging.info(f"Sending order request: {side} {quantity} {symbol} ({order_type})")

            if order_type == "MARKET":
                response = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type=order_type,
                    quantity=quantity
                )
            elif order_type == "LIMIT":
                if not price:
                    raise ValueError("Price is required for LIMIT orders.")
                response = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type=order_type,
                    timeInForce="GTC", 
                    quantity=quantity,
                    price=price
                )
            else:
                raise ValueError(f"Unsupported order type: {order_type}")

            logging.info(f"Order Success: {response}")
            return {"success": True, "data": response}

        except BinanceAPIException as e:
            error_msg = f"Binance API Error: {e.status_code} - {e.message}"
            logging.error(error_msg)
            return {"success": False, "error": error_msg}
        except Exception as e:
            error_msg = f"Unexpected Error: {str(e)}"
            logging.error(error_msg)
            return {"success": False, "error": error_msg}