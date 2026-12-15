

import pandas as pd
from pathlib import Path

def clean_stock_data(filename):

    # Locate project folders
    project_root = Path(__file__).resolve().parent.parent

    raw_path = project_root / "data" / "raw" / filename
    processed_path = project_root / "data" / "processed"

    processed_path.mkdir(parents=True, exist_ok=True)

    # Read CSV and skip Yahoo Finance's two metadata rows
    df = pd.read_csv(
        raw_path,
        skiprows=2,
        header=None,
        names=["Date", "Close", "High", "Low", "Open", "Volume"]
    )

    print("Original shape:", df.shape)

    # Convert Date into datetime
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    # Remove invalid dates
    df = df.dropna(subset=["Date"])

    # Sort dates
    df = df.sort_values("Date")

    # Remove duplicate dates
    df = df.drop_duplicates(subset=["Date"])

    # Reset index
    df = df.reset_index(drop=True)

    # Save cleaned data
    output_path = processed_path / filename
    df.to_csv(output_path, index=False)

    print("Cleaned shape:", df.shape)
    print("Saved to:", output_path)

    return df



if __name__ == "__main__":

    stock_files = [
        "RELIANCE.csv",
        "INFOSYS.csv",
        "HDFC_BANK.csv",
        "NIFTY50.csv"
    ]

    for filename in stock_files:
        print(f"\nCleaning {filename}...")

        df = clean_stock_data(filename)

        print(df.head(3))

    print("\nAll datasets processed successfully!")

