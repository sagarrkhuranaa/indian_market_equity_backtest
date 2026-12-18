
import pandas as pd
import numpy as np

#calculate daily returns, Daily returns are the percentage change in price from one day to the next.

def calculate_daily_returns(prices):

    returns = prices.pct_change()

    return returns.dropna()

#calculate cumulative returns, Cumulative returns tell us how much our investment has grown over the entire period.

def calculate_cumulative_returns(daily_returns):

    cumulative_returns = (1 + daily_returns).cumprod() - 1

    return cumulative_returns

#calculate annual volatility, Volatility measures how much daily returns fluctuate.

#Higher volatility generally means greater uncertainty in returns.

def calculate_annual_volatility(daily_returns, trading_days=252):

    annual_volatility = daily_returns.std() * np.sqrt(trading_days)

    return annual_volatility

#calculate Sharpe ratio, which tells us how much excess return an investment generates relative to its volatility.. 

def calculate_sharpe_ratio(daily_returns, risk_free_rate=0.06):

    daily_risk_free_rate = (1 + risk_free_rate) ** (1 / 252) - 1

    excess_returns = daily_returns - daily_risk_free_rate

    annual_excess_return = excess_returns.mean() * 252

    annual_volatility = daily_returns.std() * np.sqrt(252)

    if annual_volatility == 0:
        return np.nan

    sharpe_ratio = annual_excess_return / annual_volatility

    return sharpe_ratio

#calculate maximum drawdown i.e., the maximum observed loss from a peak to a trough of a portfolio, before a new peak is attained.

def calculate_max_drawdown(prices):

    cumulative_max = prices.cummax()

    drawdown = (prices / cumulative_max) - 1

    max_drawdown = drawdown.min()

    return max_drawdown

#calculate average daily return

def calculate_average_daily_return(daily_returns):

    return daily_returns.mean()

# Calculate skewness of daily returns

def calculate_skewness(daily_returns):

    skewness = daily_returns.skew()

    return skewness

# Calculate kurtosis of daily returns

def calculate_kurtosis(daily_returns):

    kurtosis = daily_returns.kurt()

    return kurtosis

# Calculate total returns

def calculate_total_returns(daily_returns):

    total_returns = (1 + daily_returns).prod() - 1

    return total_returns


# Calculate annualised returns

def calculate_annualised_returns(daily_returns, trading_days=252):

    if len(daily_returns) == 0:
        return np.nan

    total_returns = calculate_total_returns(daily_returns)

    annualised_returns = (
        (1 + total_returns) ** (trading_days / len(daily_returns))
    ) - 1

    return annualised_returns


# Calculate daily volatility

def calculate_daily_volatility(daily_returns):

    daily_volatility = daily_returns.std()

    return daily_volatility