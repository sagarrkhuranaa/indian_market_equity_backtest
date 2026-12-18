
import pandas as pd
import matplotlib.pyplot as plt
import os

from metrics import (
    calculate_cumulative_returns,
    calculate_annualised_returns,
    calculate_annual_volatility,
    calculate_sharpe_ratio,
    calculate_max_drawdown
)


# 1. Define portfolio weights

weights = {
    "Reliance": 1/3,
    "Infosys": 1/3,
    "HDFC Bank": 1/3
}


# 2. Load stock and benchmark data
instruments = {
    "Reliance": "data/processed/RELIANCE.csv",
    "Infosys": "data/processed/INFOSYS.csv",
    "HDFC Bank": "data/processed/HDFC_BANK.csv",
    "Nifty 50": "data/processed/NIFTY50.csv"
}

prices_data = {}

for name, file_path in instruments.items():

    df = pd.read_csv(file_path)

    df["Date"] = pd.to_datetime(df["Date"])

    df = df.sort_values("Date")

    prices = df.set_index("Date")["Close"]

    prices_data[name] = prices


# 3. Align closing prices and calculate daily returns

prices_df = pd.DataFrame(prices_data)

prices_df = prices_df.dropna()

returns_df = prices_df.pct_change(fill_method=None)

returns_df = returns_df.dropna()

# 4. Calculate portfolio daily returns

stock_returns = returns_df[
    ["Reliance", "Infosys", "HDFC Bank"]
]

portfolio_returns = (
    stock_returns * pd.Series(weights)
).sum(axis=1)

benchmark_returns = returns_df["Nifty 50"]


# 5. Calculate cumulative returns

portfolio_cumulative = calculate_cumulative_returns(
    portfolio_returns
)

benchmark_cumulative = calculate_cumulative_returns(
    benchmark_returns
)


# 6. Calculate portfolio performance metrics

portfolio_value = (1 + portfolio_returns).cumprod()

portfolio_value = pd.concat([
    pd.Series([1.0], index=[
        portfolio_returns.index[0] - pd.Timedelta(days=1)
    ]),
    portfolio_value
])

portfolio_report = {
    "Total Returns": portfolio_cumulative.iloc[-1],

    "Annualised Returns": calculate_annualised_returns(
        portfolio_returns
    ),

    "Annualised Volatility": calculate_annual_volatility(
        portfolio_returns
    ),

    "Sharpe Ratio": calculate_sharpe_ratio(
        portfolio_returns
    ),

    "Maximum Drawdown": calculate_max_drawdown(
        portfolio_value
    )
}


# 7. Calculate benchmark performance metrics

benchmark_value = (1 + benchmark_returns).cumprod()

benchmark_value = pd.concat([
    pd.Series([1.0], index=[
        benchmark_returns.index[0] - pd.Timedelta(days=1)
    ]),
    benchmark_value
])

benchmark_report = {
    "Total Returns": benchmark_cumulative.iloc[-1],

    "Annualised Returns": calculate_annualised_returns(
        benchmark_returns
    ),

    "Annualised Volatility": calculate_annual_volatility(
        benchmark_returns
    ),

    "Sharpe Ratio": calculate_sharpe_ratio(
        benchmark_returns
    ),

    "Maximum Drawdown": calculate_max_drawdown(
        benchmark_value
    )
}


# 8. Create performance comparison

performance_df = pd.DataFrame({
    "Portfolio": portfolio_report,
    "Nifty 50": benchmark_report
})

print("\nPORTFOLIO VS NIFTY 50")

print(performance_df.round(4))


# 9. Calculate stock correlation

correlation_matrix = stock_returns.corr()

print("\nSTOCK CORRELATION MATRIX")

print(correlation_matrix.round(4))


# 10. Save results

os.makedirs("data/processed", exist_ok=True)

performance_df.to_csv(
    "data/processed/portfolio_report.csv"
)

correlation_matrix.to_csv(
    "data/processed/correlation_matrix.csv"
)

portfolio_returns.to_csv(
    "data/processed/portfolio_returns.csv",
    header=["Portfolio Returns"]
)


# 11. Plot cumulative performance

plt.figure(figsize=(12, 6))

plt.plot(
    portfolio_cumulative,
    label="Portfolio"
)

plt.plot(
    benchmark_cumulative,
    label="Nifty 50"
)

plt.title("Portfolio vs Nifty 50 Performance")

plt.xlabel("Date")
plt.ylabel("Cumulative Returns")

plt.legend()
plt.grid()

plt.tight_layout()

plt.savefig(
    "data/processed/portfolio_vs_nifty.png"
)

plt.show()


print("\nPortfolio analysis completed successfully")
