
import yfinance as yf
from pathlib import Path
from datetime import date

# Project directories
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

# Stock market instruments
tickers = {
    "RELIANCE": "RELIANCE.NS",
    "INFOSYS": "INFY.NS",
    "HDFC_BANK": "HDFCBANK.NS",
    "NIFTY50": "^NSEI"
}

# Download historical data
for name, ticker in tickers.items():

    print(f"Downloading {name}...")

    data = yf.download(
        ticker,
        period="5y",
        interval="1d",
        auto_adjust=True,
        progress=False
    )

    if data.empty:
        print(f"No data available for {name}")
        continue

    # Save original downloaded dataset
    file_path = RAW_DATA_DIR / f"{name}.csv"
    data.to_csv(file_path)

    print(f"Saved: {file_path}")
    print(f"Rows downloaded: {len(data)}")

print("Data download process completed.")
