README.md
# Momentum + Volatility-Adjusted Hybrid Strategy
**Trading Strategy**  
Data period: Jan 1 – Jun 30, 2024 | Starting capital: $10,000 | Interval: 1-hour

---

## 📌 Overview
This repository contains a robust trading strategy for BTC-USD and ETH-USD, designed to capture short-to-medium term trends while managing risk through volatility adjustment and controlled position sizing.  

The strategy is implemented on top of the `base-bot-template` framework and is fully Dockerized for reproducibility and contest compliance.

---

## 🧩 Submission Structure


strategy-template/
├─ strategy.py # Main strategy logic
├─ startup.py # Bot entry point
├─ Dockerfile # Container definition
├─ requirements.txt # Python dependencies
└─ README.md # This documentation

reports/
├─ backtest_runner.py # Verification/backtest script
└─ backtest_report.md # Performance results

trade_logic_explanation.md # Detailed strategy explanation


---

## ⚙️ Features
- **Momentum-Based Signal**: 5-hour vs 20-hour moving averages
- **Volatility Adjustment**: Position sizing inversely proportional to recent price volatility
- **Risk Controls**: Max trade exposure 55%, max drawdown <50%
- **Reproducible Backtests**: Using hourly historical data from Yahoo Finance
- **Docker Deployment**: Run the strategy consistently in isolated containers

---

## 🏃 Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/Abdullatif74/momentum-strategy.git
cd momentum-strategy

2. Create a virtual environment
python -m venv venv
venv\Scripts\activate       # Windows
# OR
source venv/bin/activate    # macOS/Linux
pip install -r requirements.txt

3. Run the backtest
python reports/backtest_runner.py

4. Start the bot (optional)
python startup.py

📊 Backtest Summary

BTC-USD

Final Portfolio: $13,822.36

Sharpe Ratio: 0.26

Max Drawdown: -22.81%

ETH-USD

Final Portfolio: $14,850.11

Sharpe Ratio: 0.27

Max Drawdown: -29.73%

Full hourly portfolio values available in reports/backtest_report.md.

📖 Trade Logic

Detailed explanation available in trade_logic_explanation.md.

Combines momentum and volatility-adjusted position sizing

Robust risk management ensures compliance with contest drawdown rules

Fully reproducible with provided scripts

🛠 Docker Deployment
docker build -t strategy-contest .
docker run -e BOT_STRATEGY=your_strategy -p 8080:8080 strategy-contest

✅ Contest Compliance

Hourly data only (1h candles)

Maximum exposure: 55% per trade

Starting capital: $10,000

No external or synthetic data

All files required by contest included

📞 Contact

For questions, clarifications, or updates:

GitHub: Abdullatif74
