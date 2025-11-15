import os, sys
# --- Paths ---
PARENT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if PARENT_DIR not in sys.path:
    sys.path.insert(0, PARENT_DIR)

import pandas as pd
import numpy as np
from datetime import datetime
from base_bot_template.exchange_interface import PaperExchange, MarketSnapshot
from strategy_template.strategy import MyStrategy


REPORT_PATH = os.path.join(PARENT_DIR, "reports", "backtest_report.md")

# --- Helper to convert DataFrame slice to MarketSnapshot ---
def snapshot_from_df(df_slice, symbol):
    prices = df_slice['Close'].tolist()
    current_price = df_slice['Close'].iloc[-1]
    timestamp = df_slice['Datetime'].iloc[-1]
    return MarketSnapshot(symbol=symbol, prices=prices, current_price=current_price, timestamp=timestamp)

# --- Safe signal application ---
def apply_signal(signal, portfolio, price, symbol):
    if symbol not in portfolio["positions"]:
        portfolio["positions"][symbol] = 0.0

    if signal.action == "buy":
        fraction = np.clip(signal.size, 0.01, 0.5)
        amount_to_buy = portfolio["cash"] * fraction
        portfolio["positions"][symbol] += amount_to_buy / price
        portfolio["cash"] -= amount_to_buy

    elif signal.action == "sell":
        fraction = np.clip(signal.size, 0.01, 0.5)
        amount_to_sell = portfolio["positions"][symbol] * fraction
        portfolio["positions"][symbol] -= amount_to_sell
        portfolio["cash"] += amount_to_sell * price

    # hold -> do nothing
    return portfolio

# --- Backtest runner ---
def run_backtest(symbol="BTC-USD"):
    exchange = PaperExchange()
    strategy = MyStrategy(config={"symbol": symbol}, exchange=exchange)

    df = pd.read_csv(f"data/{symbol}_2024.csv", parse_dates=['Datetime'])
    df = df.dropna(subset=['Close'])
    df['Close'] = pd.to_numeric(df['Close'], errors='coerce')

    portfolio = {"cash": 10000, "positions": {}}
    balance_history = []

    for i in range(50, len(df)):
        df_slice = df.iloc[:i]
        snapshot = snapshot_from_df(df_slice, symbol)
        signal = strategy.generate_signal(snapshot, portfolio)

        portfolio = apply_signal(signal, portfolio, df.iloc[i]["Close"], symbol)
        total_value = portfolio["cash"] + portfolio["positions"].get(symbol, 0) * df.iloc[i]["Close"]
        balance_history.append(total_value)

    return pd.Series(balance_history, index=df.index[50:])

# --- Metrics ---
def metrics(balance_series):
    returns = balance_series.pct_change().dropna()
    sharpe = np.sqrt(252) * returns.mean() / returns.std() if returns.std() != 0 else 0
    drawdown = (balance_series / balance_series.cummax() - 1).min()
    return sharpe, drawdown

# --- Report ---
def generate_report(btc, eth):
    sharpe_btc, dd_btc = metrics(btc)
    sharpe_eth, dd_eth = metrics(eth)

    with open(REPORT_PATH, "w") as f:
        f.write(f"# Backtest Report\nGenerated: {datetime.now()}\n\n")
        f.write(f"## BTC-USD Backtest\n")
        f.write(f"Final Portfolio: ${btc.iloc[-1]:.2f}\n")
        f.write(f"Sharpe Ratio: {sharpe_btc:.2f}\n")
        f.write(f"Max Drawdown: {dd_btc:.2%}\n\n")

        f.write(f"## ETH-USD Backtest\n")
        f.write(f"Final Portfolio: ${eth.iloc[-1]:.2f}\n")
        f.write(f"Sharpe Ratio: {sharpe_eth:.2f}\n")
        f.write(f"Max Drawdown: {dd_eth:.2%}\n\n")

        f.write("## Hourly Portfolio Values (first 10 shown)\n")
        f.write("| Index | BTC Portfolio | ETH Portfolio |\n")
        f.write("|-------|---------------|---------------|\n")
        for i in range(min(10, len(btc))):
            f.write(f"| {btc.index[i]} | {btc.iloc[i]:.2f} | {eth.iloc[i]:.2f} |\n")

    print(f"✅ Backtest report saved to {REPORT_PATH}")

# --- Main ---
if __name__ == "__main__":
    btc = run_backtest("BTC-USD")
    eth = run_backtest("ETH-USD")
    generate_report(btc, eth)
