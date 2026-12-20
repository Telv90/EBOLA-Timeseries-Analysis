import pandas as pd
def load_dataset(file_path):
    """
    Loads a tabular dataset from a CSV file into a pandas DataFrame with standardized missing value handling and date parsing.
    
    Automatically parses 'Report_date' and 'Publication_date' columns as datetime objects while mapping common placeholder strings (such as 'NaN', 'NA', '-', and 'unknown') to standard null values.
    
    Args:
        file_path (Any): The path to the CSV file to be loaded. Accepts strings, pathlib.Path objects, or file-like objects.
    
    Returns:
        pandas.DataFrame: The loaded dataset containing the parsed dates and normalized missing values.
    """
    df = pd.read_csv(
        file_path,
        parse_dates=["Report_date", "Publication_date"],
        na_values=["NaN", "nan", "NA", "na", "N/A", "-", " ", "unknown"],
    )
    return df
def inspect_dataset(df):
    """
    Prints a quick summary of a pandas‑like DataFrame.
    
    Args:
        df: An object exposing the pandas DataFrame interface (attributes `shape`,
            `ndim`, and methods `head()` and `tail()`). The function does not
            modify the input.
    
    The function outputs:
    - The total number of rows and columns (`df.shape`).
    - The number of dimensions (`df.ndim`).
    - The first five rows (`df.head()`).
    - The last five rows (`df.tail()`).
    
    No value is returned; the information is written directly to standard output.
    """
    print("Shape:",df.shape)
    print("Dimension:",df.ndim)
    print("First five obseravtions:\n",df.head())
    print("Last five observations:\n",df.tail())
def dataset_info(df):
    """Prints concise structural and memory diagnostic information for a pandas DataFrame.
    
    Invokes the built-in DataFrame.info() method to output column data types, non-null value counts, memory consumption, and index range to the standard output stream.
    
    Args:
        df (Any): The pandas DataFrame or compatible tabular structure to analyze.
    
    Returns:
        None
    """
    print(df.info())
def descriptive_dataset(df):
    """
    Prints statistical summary metrics for a given dataset, including count, mean, standard deviation, percentiles, and extremes for all numeric columns.
    
    Args:
        df (Any): A pandas DataFrame or compatible tabular data structure containing numerical features to summarize.
    
    Returns:
        None
    """
    print(df.describe())
def examine_columns(df):
    """
    Extracts and returns the column labels from a given dataset dataframe.
    
    Args:
        df (Any): The pandas DataFrame or similar tabular data structure to inspect.
    
    Returns:
        Any: The index collection representing the column names of the dataset.
    """
    return df.columns
if __name__=="__main__":
    df = load_dataset("Data/RAW/drc_national_timeseries.csv")
    inspection=inspect_dataset(df)
    info=dataset_info(df)
    df_details=descriptive_dataset(df)
    columns=examine_columns(df)
    print(columns)
    print(info)
    print(inspection)
    print(df_details)
