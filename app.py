import argparse
import json
import logging
import sys

from binance_testnet_trader.client import BinanceFuturesTestnetClient
from binance_testnet_trader.config import load_settings
from binance_testnet_trader.exceptions import BinanceRequestError, ConfigurationError
from binance_testnet_trader.logging_config import setup_logging
from binance_testnet_trader.service import OrderService


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Place Binance Futures Testnet orders (USDT-M).")
    parser.add_argument("--symbol", required=True, help="Trading symbol, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL", "buy", "sell"], help="Order side")
    parser.add_argument(
        "--order-type",
        required=True,
        choices=["MARKET", "LIMIT", "market", "limit"],
        help="Order type",
    )
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price (required for LIMIT orders)")
    parser.add_argument("--log-level", default="INFO", help="Logging level (DEBUG, INFO, WARNING, ERROR)")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    setup_logging(args.log_level)
    logger = logging.getLogger(__name__)

    try:
        settings = load_settings()
        client = BinanceFuturesTestnetClient(settings)
        service = OrderService(client)
        result = service.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price,
        )

        order_type = args.order_type.upper()
        side = args.side.upper()
        logger.info("Order request summary:")
        print(
            json.dumps(
                {
                    "symbol": args.symbol.upper(),
                    "side": side,
                    "orderType": order_type,
                    "quantity": args.quantity,
                    "price": args.price if order_type == "LIMIT" else None,
                },
                indent=2,
            )
        )

        logger.info("Order response details:")
        print(
            json.dumps(
                {
                    "orderId": result.get("orderId"),
                    "status": result.get("status"),
                    "executedQty": result.get("executedQty"),
                    "avgPrice": result.get("avgPrice"),
                    "symbol": result.get("symbol"),
                    "side": result.get("side"),
                    "type": result.get("type"),
                },
                indent=2,
            )
        )
        logger.info("SUCCESS: Order submitted to Binance Futures Testnet.")
        return 0
    except ConfigurationError as exc:
        logger.error("Configuration error: %s", exc)
        logger.error("FAILURE: Order was not submitted.")
        return 2
    except ValueError as exc:
        logger.error("Validation error: %s", exc)
        logger.error("FAILURE: Order was not submitted.")
        return 3
    except BinanceRequestError as exc:
        logger.error("Binance request error: %s", exc)
        logger.error("FAILURE: Order was not submitted.")
        return 4
    except Exception:
        logger.exception("Unhandled application error.")
        logger.error("FAILURE: Order was not submitted.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
