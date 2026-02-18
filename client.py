import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException
from config import API_KEY, API_SECRET, BASE_URL

# Logging configuration
logging.basicConfig(
    filename="bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class BinanceFuturesClient:
    def __init__(self):
        self.client = Client(API_KEY, API_SECRET)
        self.client.FUTURES_URL = BASE_URL

    def place_order(self, symbol, side, order_type, quantity, price=None):
        try:
            logging.info(f"Placing order: {symbol} {side} {order_type} {quantity} {price}")

            if order_type == "MARKET":
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type=order_type,
                    quantity=quantity
                )

            elif order_type == "LIMIT":
                if price is None:
                    raise ValueError("Price is required for LIMIT orders")

                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type=order_type,
                    quantity=quantity,
                    price=price,
                    timeInForce="GTC"
                )

            else:
                raise ValueError("Invalid order type")

            logging.info(f"Order response: {order}")
            return order

        except BinanceAPIException as e:
            logging.error(f"Binance API Error: {e.message}")
            raise

        except Exception as e:
            logging.error(f"General Error: {str(e)}")
            raise
