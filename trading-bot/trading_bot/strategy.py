"""Simple strategy implementations for the trading bot demo."""
from collections import deque
from typing import Optional


class MovingAverageStrategy:
    """A minimal moving-average crossover strategy.

    When the short moving average crosses above the long moving average the
    strategy signals a 'buy'. When it crosses below it signals a 'sell'.
    """

    def __init__(self, short_window: int = 3, long_window: int = 10) -> None:
        if short_window >= long_window:
            raise ValueError("short_window must be smaller than long_window")
        self.short_window = short_window
        self.long_window = long_window
        self._short_prices: deque[float] = deque(maxlen=short_window)
        self._long_prices: deque[float] = deque(maxlen=long_window)
        self.position = 0  # 1 = long, -1 = short, 0 = flat

    def update(self, price: float) -> Optional[str]:
        """Feed latest price and return 'buy'/'sell' signal or None."""
        self._short_prices.append(price)
        self._long_prices.append(price)

        if len(self._long_prices) < self.long_window:
            return None

        short_avg = sum(self._short_prices) / len(self._short_prices)
        long_avg = sum(self._long_prices) / len(self._long_prices)

        if short_avg > long_avg and self.position <= 0:
            self.position = 1
            return "buy"
        if short_avg < long_avg and self.position >= 0:
            self.position = -1
            return "sell"

        return None
