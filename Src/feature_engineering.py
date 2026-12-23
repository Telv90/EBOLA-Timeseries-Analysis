from pathlib import Path

import numpy as np
import pandas as pd

from file_handler import load_dataset

file_path = (
    Path(__file__).resolve().parents[1]
    / "Data"
    / "PROCESSED"
    / "cleaned_drc_national_timeseries.csv"
)
df = load_dataset(file_path)


def _with_datetime_index(df):
    """
    Executes _with_datetime_index logic using defined processing rules.
    
    Args:
        df: Df.
    
    Raises:
        Exception: When operation execution fails.
    """
    if isinstance(df.index, pd.DatetimeIndex):
        indexed_df = df.copy()
    elif isinstance(df.index, pd.PeriodIndex):
        indexed_df = df.copy()
        indexed_df.index = indexed_df.index.to_timestamp()
    elif "Report_date" in df.columns:
        indexed_df = df.set_index(pd.to_datetime(df["Report_date"]))
    else:
        raise ValueError(
            "DataFrame must have a DatetimeIndex, PeriodIndex, "
            "or a 'Report_date' column."
        )
    return indexed_df.sort_index()


def extract_features(df):
    """
    Executes extract_features logic using defined processing rules.
    
    Args:
        df: Df.
    """
    df = _with_datetime_index(df)
    df["Year"] = df.index.year
    df["Month"] = df.index.month
    df["Hour"] = df.index.hour
    return df


def rolling_window(df):
    """
    Executes rolling_window logic using defined processing rules.
    
    Args:
        df: Df.
    """
    df = _with_datetime_index(df)
    monthly_data = df.resample("ME").mean(numeric_only=True)

    rolling_features = pd.DataFrame(index=monthly_data.index)
    rolling_features["Deaths_rolling_mean_30"] = (
        monthly_data["Deaths"].rolling(window=30, min_periods=1).mean()
    )
    rolling_features["Confirmed_rolling_mean_30"] = (
        monthly_data["Confirmed"].rolling(window=30, min_periods=1).mean()
    )
    rolling_features["Isolation_rolling_mean_7"] = (
        monthly_data["in_isolation"].rolling(window=7, min_periods=1).mean()
    )
    rolling_features["Recovered_rolling_mean_7"] = (
        monthly_data["Recovered"].rolling(window=7, min_periods=1).mean()
    )
    return rolling_features


def lag_features(df):
    """
    Executes lag_features logic using defined processing rules.
    
    Args:
        df: Df.
    """
    df = _with_datetime_index(df)
    confirmed = df[["Confirmed"]].copy()
    confirmed["Previous_day"] = confirmed["Confirmed"].shift(1)
    confirmed["Past_week"] = confirmed["Confirmed"].shift(7)
    return confirmed


def calculate_percentage_change(df):
    """
    Executes calculate_percentage_change logic using defined processing rules.
    
    Args:
        df: Df.
    """
    df = _with_datetime_index(df)
    confirmed = df[["Confirmed"]].copy()
    confirmed["Percentage_change"] = confirmed["Confirmed"].pct_change(
        fill_method=None
    ) * 100
    return confirmed


def time_features(df):
    """
    Executes time_features logic using defined processing rules.
    
    Args:
        df: Df.
    """
    df = _with_datetime_index(df)
    features = df[["Confirmed"]].copy()
    features["Year"] = features.index.year
    features["Month"] = features.index.month
    features["Quarter"] = features.index.quarter
    features["month_sin"] = np.sin(2 * np.pi * features["Month"] / 12)
    features["month_cos"] = np.cos(2 * np.pi * features["Month"] / 12)
    return features


if __name__ == "__main__":
    print(extract_features(df))
    print(rolling_window(df))
    print(lag_features(df))
    print(calculate_percentage_change(df))
    print(time_features(df))
