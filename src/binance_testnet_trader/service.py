import logging
from typing import Any

from .client import BinanceFuturesTestnetClient

logger = logging.getLogger(__name__)

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


class OrderService:
    def __init__(self, client: BinanceFuturesTestnetClient) -> None:
        self._client = client

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float | None = None,
    ) -> dict[str, Any]:
        cleaned_symbol = symbol.strip().upper()
        cleaned_side = side.strip().upper()
        cleaned_type = order_type.strip().upper()

        if not cleaned_symbol:
            raise ValueError("Symbol cannot be empty.")
        if cleaned_side not in VALID_SIDES:
            raise ValueError("Side must be BUY or SELL.")
        if cleaned_type not in VALID_ORDER_TYPES:
            raise ValueError("Order type must be MARKET or LIMIT.")
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        if cleaned_type == "LIMIT" and (price is None or price <= 0):
            raise ValueError("Price is required and must be greater than zero for LIMIT orders.")
        if cleaned_type == "MARKET" and price is not None:
            raise ValueError("Price should not be provided for MARKET orders.")

        logger.debug(
            "Submitting order | symbol=%s side=%s type=%s quantity=%s price=%s",
            cleaned_symbol,
            cleaned_side,
            cleaned_type,
            quantity,
            price,
        )
        return self._client.place_order(
            symbol=cleaned_symbol,
            side=cleaned_side,
            order_type=cleaned_type,
            quantity=quantity,
            price=price,
        )
