import yfinance as yf
import os

# Folder to save CSVs
os.makedirs("data", exist_ok=True)

# Symbols
symbols = ["BTC-USD", "ETH-USD"]

# Download hourly data
for symbol in symbols:
    print(f"Downloading {symbol}...")
    data = yf.download(
        tickers=symbol,
        start="2024-01-01",
        end="2024-06-30",
        interval="1h",       # Hourly interval
        progress=True
    )
    
    # Reset index to have datetime as a column
    data.reset_index(inplace=True)
    
    # Save CSV
    filename = f"data/{symbol}_2024.csv"
    data.to_csv(filename, index=False)
    print(f"Saved {filename}")
