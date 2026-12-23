from pathlib import Path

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
    if isinstance(df.index, (pd.DatetimeIndex, pd.TimedeltaIndex, pd.PeriodIndex)):
        return df
    if "Report_date" not in df.columns:
        raise ValueError(
            "DataFrame must have a time-based index or a 'Report_date' column."
        )
    return df.set_index(pd.to_datetime(df["Report_date"]))


def resample_monthly(df):
    df = _with_datetime_index(df)
    monthly_data=(
        df.resample("ME").agg(
            {
                "Confirmed":"sum",
                "Deaths":"sum",
                "in_isolation":"sum",
                "Recovered":"sum",
            }
        )
    )
    print(monthly_data)
def period_statistics(df):
    statistical_report=(df.set_index("Report_date").groupby("Status").agg(
        {
            "Confirmed":"sum",
            "Confirmed":"mean",
            "Confirmed":"max",
            "Confirmed":"min",
            "Confirmed":"std",
            "Deaths":"sum",
            "Deaths":"mean",
            "Deaths":"max",
            "Deaths":"min",
            "Deaths":"std",
            "in_isolation":"sum",
            "in_isolation":"mean",
            "in_isolation":"max",
            "in_isolation":"min",
            "in_isolation":"std",
            "Recovered":"sum",
            "Recovered":"mean",
            "Recovered":"max",
            "Recovered":"min",
            "Recovered":"std"
        }
    ))
    print(statistical_report)
def time_period_comparison(df):
    df = _with_datetime_index(df)
    monthly_death_trends=(
        df["Deaths"].resample("ME").mean()
    )
    annual_death_trends=(
        df["Deaths"].resample("YE").mean()
    )
    quarterly_death_trends=(
        df["Deaths"].resample("QE").mean()
    )
    print(monthly_death_trends)
    print(annual_death_trends)
    print(quarterly_death_trends)
if __name__=="__main__":
    monthly_resample=resample_monthly(df)
    report=period_statistics(df)
    time_comparison=time_period_comparison(df)
