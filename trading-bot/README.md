# Minimal Trading Bot

This folder contains a minimal, local demo of a trading bot.

- `trading_bot/` - package with a mock exchange client and a simple strategy
- `run_bot.py` - runner script that demonstrates polling prices and reacting to signals

Run the demo:

```bash
python3 run_bot.py
```

Notes:

- The `MockExchangeClient` is a placeholder; replace with a real exchange/client implementation.
- The `MovingAverageStrategy` is intentionally simple and for demonstration only.
