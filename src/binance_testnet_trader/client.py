import logging
from typing import Any

from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException

from .config import Settings
from .exceptions import BinanceRequestError

logger = logging.getLogger(__name__)


class BinanceFuturesTestnetClient:
    def __init__(self, settings: Settings) -> None:
        self._client = Client(settings.api_key, settings.api_secret)
        self._client.FUTURES_URL = settings.base_url
        logger.debug("Initialized Binance futures testnet client with URL: %s", settings.base_url)

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float | None = None,
    ) -> dict[str, Any]:
        try:
            payload: dict[str, Any] = {
                "symbol": symbol,
                "side": side.upper(),
                "type": order_type.upper(),
                "quantity": quantity,
            }

            if payload["type"] == "LIMIT":
                payload["price"] = price
                payload["timeInForce"] = "GTC"

            response = self._client.futures_create_order(**payload)
            logger.info(
                "Order placed successfully | symbol=%s side=%s type=%s quantity=%s price=%s orderId=%s",
                symbol,
                side,
                order_type,
                quantity,
                price,
                response.get("orderId"),
            )
            return response
        except (BinanceAPIException, BinanceRequestException) as exc:
            logger.exception("Binance API request failed while placing order.")
            raise BinanceRequestError(str(exc)) from exc
        except Exception as exc:
            logger.exception("Unexpected error while placing order.")
            raise BinanceRequestError(f"Unexpected error: {exc}") from exc
