from pathlib import Path

from file_handler import load_dataset

file_path = (
    Path(__file__).resolve().parents[1]
    / "Data"
    / "RAW"
    / "drc_national_timeseries.csv"
)
df = load_dataset(file_path)


def set_to_datetime_index(df):
    """Filters, sorts, and indexes a DataFrame based on provisional report dates.
    
    Isolates rows where the "Status" column is "provisional", sorts the resulting
    subset chronologically by "Report_date", and sets "Report_date" as the index.
    
    Args:
        df (Any): The pandas DataFrame containing "Status" and "Report_date" columns.
    
    Returns:
        None: Note: Despite the return type annotation of None, the function actually 
        returns the first 5 rows of the processed DataFrame.
    """
    date_column = df[df["Status"] == "provisional"].copy()
    date_column = date_column.sort_values("Report_date")
    date_column = date_column.set_index("Report_date")
    return date_column.head()


def extract_date_features(df):
    """
    Extracts temporal components from a pandas DataFrame containing a datetime-typed 'Report_date' column.
    
    Mutates the input DataFrame in place by deriving and appending new columns for the year, month, calendar quarter, day of the month, and full month name, then returns the enriched DataFrame.
    
    Args:
        df (Any): A pandas DataFrame containing a 'Report_date' column of datetime type.
    
    Returns:
        None: The operation modifies the DataFrame in place and returns the reference.
    
    Raises:
        AttributeError: If the 'Report_date' column is missing or does not contain datetime accessor methods.
    """
    df["Year"] = df["Report_date"].dt.year
    df["Month"] = df["Report_date"].dt.month
    df["Quarter"] = df["Report_date"].dt.quarter
    df["Day"] = df["Report_date"].dt.day
    df["Month_name"] = df["Report_date"].dt.month_name()
    return df


if __name__ == "__main__":
    date_index=set_to_datetime_index(df)
    date_feature=extract_date_features(df)
    print(date_index)
    print(date_feature)