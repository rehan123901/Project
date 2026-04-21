from dataclasses import dataclass
import os

from dotenv import load_dotenv

from .exceptions import ConfigurationError


@dataclass(frozen=True)
class Settings:
    api_key: str
    api_secret: str
    base_url: str = "https://testnet.binancefuture.com"


def load_settings() -> Settings:
    load_dotenv()

    api_key = os.getenv("BINANCE_API_KEY", "").strip()
    api_secret = os.getenv("BINANCE_API_SECRET", "").strip()
    base_url = os.getenv("BINANCE_TESTNET_URL", "https://testnet.binancefuture.com").strip()

    if not api_key:
        raise ConfigurationError("Missing BINANCE_API_KEY in environment.")
    if not api_secret:
        raise ConfigurationError("Missing BINANCE_API_SECRET in environment.")
    if not base_url:
        raise ConfigurationError("BINANCE_TESTNET_URL cannot be empty.")

    return Settings(api_key=api_key, api_secret=api_secret, base_url=base_url)
