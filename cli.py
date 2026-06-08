import argparse
import logging

from bot.client import get_client
from bot.orders import place_order
from bot.validators import (
    validate_side,
    validate_order_type
)
from bot.logging_config import setup_logger

setup_logger()

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True)

parser.add_argument("--price")

args = parser.parse_args()

try:

    side = validate_side(args.side)
    order_type = validate_order_type(args.type)

    if order_type == "LIMIT" and not args.price:
        raise ValueError(
            "Price is required for LIMIT order"
        )

    client = get_client()

    print("\nORDER SUMMARY")
    print(f"Symbol: {args.symbol}")
    print(f"Side: {side}")
    print(f"Type: {order_type}")
    print(f"Quantity: {args.quantity}")

    response = place_order(
        client,
        args.symbol,
        side,
        order_type,
        args.quantity,
        args.price
    )

    print("\nSUCCESS")

    print("Order ID:",
          response.get("orderId"))

    print("Status:",
          response.get("status"))

    print("Executed Qty:",
          response.get("executedQty"))

except Exception as e:

    logging.error(str(e))

    print("\nFAILED")
    print(str(e))