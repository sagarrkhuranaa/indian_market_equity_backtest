
import pandas as pd
import matplotlib.pyplot as plt

from metrics import (
    calculate_annualised_returns,
    calculate_annual_volatility,
    calculate_sharpe_ratio,
    calculate_max_drawdown
)


# 1. Load Reliance data

df = pd.read_csv("data/processed/RELIANCE.csv")

df["Date"] = pd.to_datetime(df["Date"])

df = df.sort_values("Date")

df = df.set_index("Date")

prices = df["Close"]


# 2. Calculate moving averages

df["SMA_50"] = prices.rolling(window=50).mean()

df["SMA_200"] = prices.rolling(window=200).mean()


# 3. Generate trading signals

df["Signal"] = 0

df.loc[df["SMA_50"] > df["SMA_200"], "Signal"] = 1

# Shift signal to avoid look-ahead bias

df["Position"] = df["Signal"].shift(1)

df["Position"] = df["Position"].fillna(0)


# 4. Calculate daily market returns

df["Market_Return"] = prices.pct_change(fill_method=None)


# 5. Calculate strategy returns

df["Strategy_Return"] = (
    df["Position"] * df["Market_Return"]
)


# 6. Include transaction costs

transaction_cost = 0.001

df["Trade"] = df["Position"].diff().abs()

df["Trade"] = df["Trade"].fillna(df["Position"].abs())

df["Strategy_Return"] = (
    df["Strategy_Return"] -
    df["Trade"] * transaction_cost
)


# 7. Remove missing observations

df = df.dropna(
    subset=["Market_Return", "Strategy_Return"]
)


# 8. Calculate cumulative returns

df["Buy_Hold"] = (1 + df["Market_Return"]).cumprod()

df["Strategy"] = (1 + df["Strategy_Return"]).cumprod()


# 9. Calculate performance metrics

strategy_report = {

    "Total Returns": df["Strategy"].iloc[-1] - 1,

    "Annualised Returns": calculate_annualised_returns(
        df["Strategy_Return"]
    ),

    "Annualised Volatility": calculate_annual_volatility(
        df["Strategy_Return"]
    ),

    "Sharpe Ratio": calculate_sharpe_ratio(
        df["Strategy_Return"]
    ),

    "Maximum Drawdown": calculate_max_drawdown(
        df["Strategy"]
    )
}


buy_hold_report = {

    "Total Returns": df["Buy_Hold"].iloc[-1] - 1,

    "Annualised Returns": calculate_annualised_returns(
        df["Market_Return"]
    ),

    "Annualised Volatility": calculate_annual_volatility(
        df["Market_Return"]
    ),

    "Sharpe Ratio": calculate_sharpe_ratio(
        df["Market_Return"]
    ),

    "Maximum Drawdown": calculate_max_drawdown(
        df["Buy_Hold"]
    )
}


# 10. Compare strategy with Buy and Hold

performance_df = pd.DataFrame({

    "Moving Average Strategy": strategy_report,

    "Buy and Hold": buy_hold_report

})

print("\nBACKTESTING PERFORMANCE REPORT")

print(performance_df.round(4))


# 11. Plot cumulative performance

plt.figure(figsize=(12, 6))

plt.plot(
    df.index,
    df["Strategy"],
    label="Moving Average Strategy"
)

plt.plot(
    df.index,
    df["Buy_Hold"],
    label="Buy and Hold"
)

plt.title("Reliance: Strategy vs Buy and Hold")

plt.xlabel("Date")

plt.ylabel("Growth of ₹1")

plt.legend()

plt.grid()

plt.tight_layout()

plt.savefig("data/processed/backtest_results.png")

plt.show()


# 12. Save results

df.to_csv("data/processed/backtest_details.csv")

performance_df.to_csv("data/processed/backtest_report.csv")

print("\nBacktesting completed successfully")
