class TradingAppError(Exception):
    """Base application exception."""


class ConfigurationError(TradingAppError):
    """Raised when required config is missing or invalid."""


class BinanceRequestError(TradingAppError):
    """Raised when a Binance API call fails."""
