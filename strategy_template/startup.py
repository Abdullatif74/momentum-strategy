import sys
import os
from datetime import datetime

# Add parent directory to Python path (so imports work everywhere)
PARENT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if PARENT_DIR not in sys.path:
    sys.path.insert(0, PARENT_DIR)


from strategy_template.strategy import MyStrategy
from base_bot_template.exchange_interface import PaperExchange



if __name__ == "__main__":
    # Define a simple config (you can extend it)
    config = {
        "symbol": "BTC-USD",
        "interval": "1h",
        "starting_balance": 10000,
    }

    # Initialize exchange and strategy with required args
    exchange = PaperExchange()
    strategy = MyStrategy(config=config, exchange=exchange)
    
    # Example backtest loop
    symbol = config["symbol"]
    snapshot = exchange.fetch_market_snapshot(symbol, limit=50)
    portfolio = {"cash": 10000, "positions": {}}

    signal = strategy.generate_signal(snapshot, portfolio)
    print(f"{datetime.utcnow()} | Signal: {signal.action}, Size: {signal.size}")

