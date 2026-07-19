"""
CashSense — data preprocessing and feature engineering.

Turns raw transaction/repayment records into the features used by
the forecasting and risk models: income volatility, expense-to-income
ratio, seasonal indicators, missed-payment streaks.
"""

import pandas as pd


def load_transactions(path: str) -> pd.DataFrame:
    """Load raw transaction data from CSV."""
    return pd.read_csv(path, parse_dates=["date"])


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate transactions into borrower-level features.

    TODO:
      - monthly inflow / outflow aggregation
      - income volatility (rolling std)
      - expense-to-income ratio
      - missed-payment streak count
    """
    raise NotImplementedError
