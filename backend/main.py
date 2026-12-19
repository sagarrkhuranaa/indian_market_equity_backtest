
import pandas as pd

from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


# Project paths

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"


# Create FastAPI application

app = FastAPI(
    title="Indian Market Equity API",
    description="API for stock analysis and backtesting results",
    version="1.0"
)


# Allow React frontend to communicate with backend

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Helper function to load CSV files

def load_csv(filename, index_col=0):

    file_path = DATA_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(f"{filename} not found")

    df = pd.read_csv(file_path, index_col=index_col)

    return df


# Home endpoint

@app.get("/")
def home():

    return {
        "message": "Indian Market Equity API is running"
    }


# Comparative performance endpoint

@app.get("/api/comparison")
def get_comparison():

    df = load_csv("comparative_performance.csv")

    return df.to_dict()


# Portfolio endpoint

@app.get("/api/portfolio")
def get_portfolio():

    performance = load_csv("portfolio_report.csv")

    correlation = load_csv("correlation_matrix.csv")

    return {
        "performance": performance.to_dict(),
        "correlation": correlation.to_dict()
    }


# Backtesting endpoint



@app.get("/api/backtest")
def get_backtest():

    report = load_csv("backtest_report.csv")

    # Read details without converting Date into an index
    details = pd.read_csv(
        DATA_DIR / "backtest_details.csv"
    )

    # Convert dates into strings
    details["Date"] = pd.to_datetime(
        details["Date"]
    ).dt.strftime("%Y-%m-%d")

    # Select required columns
    details = details[
        ["Date", "Strategy", "Buy_Hold"]
    ]

    return {
        "report": report.to_dict(),
        "details": details.to_dict(orient="records")
    }



# Portfolio returns endpoint

@app.get("/api/portfolio-returns")
def get_portfolio_returns():

    df = load_csv("portfolio_returns.csv")

    df = df.reset_index()

    df["Date"] = pd.to_datetime(
        df["Date"]
    ).dt.strftime("%Y-%m-%d")

    return df.to_dict(orient="records")


# Stock prices endpoint

@app.get("/api/prices")
def get_prices():

    instruments = {
        "Reliance": "RELIANCE.csv",
        "Infosys": "INFOSYS.csv",
        "HDFC Bank": "HDFC_BANK.csv",
        "Nifty 50": "NIFTY50.csv"
    }

    result = {}

    for name, filename in instruments.items():

        df = pd.read_csv(DATA_DIR / filename)

        df["Date"] = pd.to_datetime(
            df["Date"]
        ).dt.strftime("%Y-%m-%d")

        result[name] = df[
            ["Date", "Close"]
        ].to_dict(orient="records")

    return result
