"""Exchange client placeholder.

This module provides a minimal, mock exchange client. Replace with a real
API client when integrating with an exchange.
"""
import time
import random
from typing import Dict


class MockExchangeClient:
    """Simple mock client that returns a drifting random price and fakes orders."""

    def __init__(self) -> None:
        self._seed = time.time()

    def get_price(self, symbol: str) -> float:
        """Return a pseudo-random price for the given symbol."""
        base = 1000.0
        noise = random.uniform(-10.0, 10.0)
        return round(base + noise, 2)

    def place_order(self, side: str, quantity: float, symbol: str) -> Dict:
        """Pretend to place an order and return an order summary."""
        order = {
            "id": int(time.time() * 1000),
            "symbol": symbol,
            "side": side,
            "quantity": quantity,
            "status": "filled",
        }
        return order
