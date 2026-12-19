
import pandas as pd
import matplotlib.pyplot as plt
from metrics import (
    calculate_daily_returns,
    calculate_cumulative_returns,
    calculate_annualised_returns,
    calculate_annual_volatility,
    calculate_average_daily_return,
    calculate_sharpe_ratio,
    calculate_max_drawdown,
    calculate_skewness,
    calculate_kurtosis
)


# 1. Define our instruments

instruments = {
    "Reliance": "data/processed/RELIANCE.csv",
    "Infosys": "data/processed/INFOSYS.csv",
    "HDFC Bank": "data/processed/HDFC_BANK.csv",
    "Nifty 50": "data/processed/NIFTY50.csv"
}


# 2. Load and prepare datasets

data = {}
prices_data = {}

for name, file_path in instruments.items():

    df = pd.read_csv(file_path)

    df["Date"] = pd.to_datetime(df["Date"])

    df = df.sort_values("Date")

    df = df.set_index("Date")

    prices = pd.to_numeric(df["Close"], errors="raise")

    prices_data[name] = prices

    data[name] = df

    print(f"{name} loaded successfully")


# 3. Calculate daily returns

daily_returns = {}

for name, prices in prices_data.items():

    returns = calculate_daily_returns(prices)

    daily_returns[name] = returns


# 4. Align returns using common trading dates

daily_returns_df = pd.DataFrame(daily_returns)

common_returns = daily_returns_df.dropna()

print("\nCOMMON TRADING DATE SUMMARY")

print("First date:", common_returns.index.min())

print("Last date:", common_returns.index.max())

print("\nCommon observations:")

print(common_returns.count())


# 5. Calculate comparative performance metrics

cumulative_returns = {}

performance_results = {}

for name in common_returns.columns:

    returns = common_returns[name]

    prices = prices_data[name].reindex(common_returns.index)

    # Calculate cumulative returns

    cumulative = calculate_cumulative_returns(returns)

    cumulative_returns[name] = cumulative

    # Calculate total returns

    total_returns = cumulative.iloc[-1]

    # Calculate all performance metrics

    performance_results[name] = {

        "Total Returns": total_returns,

        "Annualised Returns": calculate_annualised_returns(returns),

        "Average Daily Return": calculate_average_daily_return(returns),

        "Daily Volatility": returns.std(),

        "Annualised Volatility": calculate_annual_volatility(returns),

        "Sharpe Ratio": calculate_sharpe_ratio(returns),

        "Maximum Drawdown": calculate_max_drawdown(prices),

        "Skewness": calculate_skewness(returns),

        "Kurtosis": calculate_kurtosis(returns)
    }


# 6. Generate comparative performance report

performance_df = pd.DataFrame(performance_results)

print("\nCOMPARATIVE PERFORMANCE REPORT")

print(performance_df.round(4))

# 7. Cumulative Returns Chart

cumulative_returns_df = pd.DataFrame(cumulative_returns)

cumulative_returns_df.plot(
    figsize=(12, 6),
    title="Cumulative Returns Comparison"
)

plt.ylabel("Cumulative Returns")
plt.xlabel("Date")
plt.grid()
plt.tight_layout()
plt.savefig("data/processed/cumulative_returns.png")
plt.show()


# 8. Annualised Volatility Chart

performance_df.loc["Annualised Volatility"].plot(
    kind="bar",
    figsize=(10, 5),
    title="Annualised Volatility Comparison"
)

plt.ylabel("Volatility")
plt.tight_layout()
plt.savefig("data/processed/annualised_volatility.png")
plt.show()


# 9. Maximum Drawdown Chart

performance_df.loc["Maximum Drawdown"].plot(
    kind="bar",
    figsize=(10, 5),
    title="Maximum Drawdown Comparison"
)

plt.ylabel("Maximum Drawdown")
plt.tight_layout()
plt.savefig("data/processed/maximum_drawdown.png")
plt.show()

# Save comparative performance report

performance_df.to_csv(
    "data/processed/comparative_performance.csv"
)

print("Comparative performance report saved successfully")