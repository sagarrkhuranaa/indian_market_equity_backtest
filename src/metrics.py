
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



