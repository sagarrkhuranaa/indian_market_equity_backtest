
import pandas as pd
import numpy as np

from src.metrics import (
    calculate_daily_returns,
    calculate_cumulative_returns,
    calculate_annual_volatility,
    calculate_max_drawdown,
    calculate_average_daily_return
)


def test_daily_returns():

    prices = pd.Series([100, 110, 121])

    returns = calculate_daily_returns(prices)

    expected = pd.Series([0.10, 0.10], index=[1, 2])

    pd.testing.assert_series_equal(
        returns,
        expected
    )


def test_cumulative_returns():

    returns = pd.Series([0.10, 0.10])

    result = calculate_cumulative_returns(returns)

    assert np.isclose(result.iloc[-1], 0.21)


def test_annual_volatility():

    returns = pd.Series([0.01, -0.01, 0.02, -0.02])

    result = calculate_annual_volatility(returns)

    expected = returns.std() * np.sqrt(252)

    assert np.isclose(result, expected)


def test_average_daily_return():

    returns = pd.Series([0.01, 0.02, 0.03])

    result = calculate_average_daily_return(returns)

    assert np.isclose(result, 0.02)


def test_max_drawdown():

    prices = pd.Series([100, 120, 90, 110])

    result = calculate_max_drawdown(prices)

    assert np.isclose(result, -0.25)
