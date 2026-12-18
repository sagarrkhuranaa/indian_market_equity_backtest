
import pandas as pd


def test_trading_position():

    signals = pd.Series([0, 1, 1, 0, 0])

    positions = signals.shift(1).fillna(0).astype(int)

    expected = pd.Series([0, 0, 1, 1, 0])

    pd.testing.assert_series_equal(
        positions,
        expected
    )
