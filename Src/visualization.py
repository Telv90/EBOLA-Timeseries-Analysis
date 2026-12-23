from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

from file_handler import load_dataset


# -----------------------------------
# 1. PATH CONFIGURATION
# -----------------------------------

BASE_DIR = Path(__file__).resolve().parents[1]

file_path = (
    BASE_DIR
    / "Data"
    / "PROCESSED"
    / "cleaned_drc_national_timeseries.csv"
)

CHART_DIR = BASE_DIR / "Charts"
CHART_DIR.mkdir(parents=True, exist_ok=True)

df = load_dataset(file_path)

sns.set_theme(
    style="darkgrid",
    palette="deep",
    context="notebook"
)


# -----------------------------------
# 2. DATETIME PROCESSING
# -----------------------------------

def _with_datetime_index(df):

    indexed_df = df.copy()

    if isinstance(indexed_df.index, pd.DatetimeIndex):
        pass

    elif isinstance(indexed_df.index, pd.PeriodIndex):
        indexed_df.index = indexed_df.index.to_timestamp()

    elif "Report_date" in indexed_df.columns:
        indexed_df["Report_date"] = pd.to_datetime(
            indexed_df["Report_date"],
            errors="coerce"
        )

        indexed_df = indexed_df.dropna(subset=["Report_date"])
        indexed_df = indexed_df.set_index("Report_date")

    else:
        raise ValueError(
            "DataFrame must have a DatetimeIndex, PeriodIndex "
            "or Report_date column."
        )

    return indexed_df.sort_index()


# -----------------------------------
# 3. SAVE PLOT FUNCTION
# -----------------------------------

def save_plot(figure, filename):

    output_path = CHART_DIR/ filename

    figure.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    print(f"Chart saved successfully: {output_path}")


# -----------------------------------
# 4. TIME SERIES LINE PLOT
# -----------------------------------

def time_series_line_plot(df):

    df = _with_datetime_index(df)

    figure, ax = plt.subplots(figsize=(12, 5))

    ax.plot(
        df.index,
        df["Confirmed"],
        color="crimson",
        marker="D",
        linestyle="--",
        markersize=5,
        alpha=0.7,
        label="Confirmed cases"
    )

    ax.set_title(
        "EBOLA DISEASE ANALYSIS",
        fontsize=16,
        color="forestgreen"
    )

    ax.set_xlabel("Report date")
    ax.set_ylabel("Confirmed cases")

    ax.legend(loc="best")

    figure.autofmt_xdate()
    figure.tight_layout()

    save_plot(figure, "confirmed_cases_timeseries.jpg")

    plt.show()
    plt.close(figure)


# -----------------------------------
# 5. KDE DISTRIBUTION PLOT
# -----------------------------------

def plot_distribution(df):

    recovered = pd.to_numeric(
        df["Recovered"],
        errors="coerce"
    ).dropna()

    figure, ax = plt.subplots(figsize=(12, 5))

    sns.kdeplot(
        x=recovered,
        fill=True,
        color="blue",
        ax=ax
    )

    ax.set_title("EBOLA RECOVERY DENSITY")
    ax.set_xlabel("Recovered patients")
    ax.set_ylabel("Density")

    figure.tight_layout()

    save_plot(figure, "recovery_density.jpg")

    plt.show()
    plt.close(figure)


# -----------------------------------
# 6. HISTOGRAM
# -----------------------------------

def hist_distribution(df):

    deaths = pd.to_numeric(
        df["Deaths"],
        errors="coerce"
    ).dropna()

    figure, ax = plt.subplots(figsize=(12, 5))

    sns.histplot(
        x=deaths,
        bins=10,
        color="red",
        kde=True,
        ax=ax
    )

    ax.set_title("EBOLA DEATH DISTRIBUTION")
    ax.set_xlabel("Deaths")
    ax.set_ylabel("Frequency")

    figure.tight_layout()

    save_plot(figure, "death_distribution.jpg")

    plt.show()
    plt.close(figure)
def subplots_dist(df):
    confirmed=df["Confirmed"]
    deaths=df["Deaths"]
    recovered_patients=df["Recovered"]
    isolated_patients=df["in_isolation"]
    x=np.arange(len(df["Status"]))
    width=0.35
    figure,ax=plt.subplots(figsize=(10,6))
    bars1=ax.bar(
        x-width/2,
        deaths,
        width,
        label="Deaths",
        color="red"
    )
    bars2=ax.bar(
        x+width/2,
        confirmed,
        color="violet"

    )
    bars3=ax.bar(
        x-width/2,
        recovered_patients,
        color="orange",
    )
    bars4=ax.bar(
        x+width/2,
        isolated_patients,
        color="#006400"
    )
    ax.set_title("EBOLA DESCRIPTIVE CASE ANALYSIS")
    ax.set_xlabel("Status")
    ax.set_ylabel("Patients")
    ax.set_xticks(x)
    ax.set_xticklabels(df["Status"])
    ax.legend(loc="best",labels="Ebola patients",fontsize=10)
    ax.bar_label(bars1,padding=2)
    ax.bar_label(bars2,padding=2)
    ax.bar_label(bars3,padding=2)
    ax.bar_label(bars4,padding=2)
    plt.tight_layout()
    save_plot(figure,"subplots.jpg")
    plt.show()
    plt.close(figure)


# -----------------------------------
# 7. MAIN EXECUTION
# -----------------------------------

if __name__ == "__main__":

    time_series_line_plot(df)

    plot_distribution(df)

    hist_distribution(df)
    subplots_dist(df)