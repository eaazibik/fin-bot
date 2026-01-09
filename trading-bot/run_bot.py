#!/usr/bin/env python3
"""Runner script for the minimal trading bot demo."""
import logging
import time

from trading_bot.config import SYMBOL, POLL_INTERVAL, QUANTITY, ITERATIONS, SHORT_WINDOW, LONG_WINDOW
from trading_bot.exchange import MockExchangeClient
from trading_bot.strategy import MovingAverageStrategy


logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")


def main() -> None:
    client = MockExchangeClient()
    strategy = MovingAverageStrategy(short_window=SHORT_WINDOW, long_window=LONG_WINDOW)

    logging.info("Starting trading bot demo for %s", SYMBOL)

    for iteration in range(ITERATIONS):
        price = client.get_price(SYMBOL)
        logging.info("%s price=%.2f (iter %d/%d)", SYMBOL, price, iteration + 1, ITERATIONS)

        signal = strategy.update(price)
        if signal == "buy":
            order = client.place_order("buy", QUANTITY, SYMBOL)
            logging.info("Placed buy order: %s", order)
        elif signal == "sell":
            order = client.place_order("sell", QUANTITY, SYMBOL)
            logging.info("Placed sell order: %s", order)

        time.sleep(POLL_INTERVAL)

    logging.info("Finished demo run")


if __name__ == "__main__":
    main()
