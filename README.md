# DRC National Time-Series Analysis

This project explores a national situation-report dataset stored as a CSV. The current code focuses on loading and inspecting the data, parsing report dates, and deriving basic calendar features. It is an exploratory codebase; forecasting, resampling, and seasonality analysis are not yet implemented in the current files.

## Project layout

```text
.
├── architecture.svg
├── Data/
│   ├── RAW/
│   │   └── drc_national_timeseries.csv
│   └── PROCESSED/                 # No generated files yet
├── Charts/                        # No generated charts yet
├── NoteBooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_datetime_processing.ipynb
│   ├── 03_time_series_analysis.ipynb
│   ├── 04_seasonality_trends.ipynb
│   └── 05_time_series.ipynb
├── Src/
│   ├── datetime_processing.py
│   ├── feature_engineering.py     
│   ├── file_handler.py
│   ├── resampling.py              
│   └── visualization.py                                   
├── requirements.txt
└── README.md
```

`01_data_exploration.ipynb` contains the current exploratory analysis. `02_datetime_processing.ipynb` converts the dataset to timeseries dataset.
`03_time_series.ipynb` On this notebook we prepare data for ML preprocessing using lag features,rolling statistics and some Exploratory Data Analysis(EDA)
`04_seasonality.ipynb` On this notebook we investigate wether time series data follows recurring patterns over particular periods of time.

## Dataset

The source file is [`Data/RAW/drc_national_timeseries.csv`](Data/RAW/drc_national_timeseries.csv). It includes these fields:

| Column | Meaning |
| --- | --- |
| `Sitrep` | Situation-report identifier |
| `Report_date` | Date associated with the report; used as the time-series date |
| `Publication_date` | Publication date |
| `Provinces`, `Zones` | Geographic counts recorded in the report |
| `Confirmed`, `Deaths`, `Recovered` | Reported case and outcome counts |
| `cfr_pct` | Case-fatality rate percentage as recorded in the data |
| `in_isolation`, `Suspects-today` | Isolation and suspected-case measures |
| `Contact_tracing` | Contact-tracing measure as recorded in the data |
| `Source_pdf` | Source report filename |
| `Status` | Report status, including values such as `provisional` and `final` |

The loader parses `Report_date` and `Publication_date` as dates and treats common placeholders (such as `NA`, `-`, and `unknown`) as missing values.

## Current workflow

The source scripts and the exploration notebook each read the raw CSV; the notebook does not currently call the scripts as a shared pipeline.

```mermaid
flowchart TD
    CSV["Raw national time-series CSV"]
    CSV --> Loader["Src/file_handler.py<br/>load_dataset"]
    Loader --> Inspect["Shape, head/tail, schema,<br/>descriptive statistics, columns"]
    Loader --> Dates["Src/datetime_processing.py"]
    Dates --> Preview["Filter Status = provisional<br/>sort by Report_date<br/>set Report_date as index"]
    Dates --> Features["Add Year, Month, Quarter,<br/>Day, Month_name"]
    CSV --> Notebook["NoteBooks/01_data_exploration.ipynb"]
    Notebook --> Explore["Missing-value checks,<br/>summary statistics, draft<br/>IQR/outlier calculations"]
```

`set_to_datetime_index()` currently returns only the first five rows of the provisional subset as a preview. `extract_date_features()` adds five columns to its input DataFrame in place.

## Run the scripts

Run commands from the project root in PowerShell. Python 3 and the packages in `requirements.txt` are needed.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Run either script from the project root:

```powershell
python Src\file_handler.py
python Src\datetime_processing.py
```

The first script loads the CSV and prints dataset inspection and summary information. The second loads the same CSV, prints a date-indexed preview of provisional reports, and prints the dataset with the derived date features.

To explore the notebook, open `NoteBooks/01_data_exploration.ipynb` in VS Code with the Jupyter extension or in a Jupyter environment. The notebooks are separate exploratory documents; no notebook execution is required to run the Python scripts.

## Date-processing detail

```mermaid
flowchart LR
    Input["Loaded DataFrame<br/>Report_date parsed as datetime"]
    Input --> Filter["Keep rows where<br/>Status = provisional"]
    Filter --> Sort["Sort ascending<br/>by Report_date"]
    Sort --> Index["Set Report_date<br/>as the index"]
    Index --> FirstFive["Return first five rows"]
    Input --> Extract["Extract calendar components<br/>from Report_date"]
    Extract --> Year["Year"]
    Extract --> Month["Month and Month_name"]
    Extract --> Quarter["Quarter"]
    Extract --> Day["Day"]
```

## Current scope and limitations

- The exploration notebook checks missing values, computes descriptive summaries for selected numeric columns, includes draft IQR/outlier calculations, and fills missing values with zero for selected measures.
- `Src/feature_engineering.py`, `Src/resampling.py`, and `Src/visualization.py` are currently empty.
- `main.py` is currently empty; run the source scripts directly using the commands above.
- No code currently saves processed data to `Data/PROCESSED/` or charts to `Charts/`.
- The filenames for time-series, seasonality, and trend notebooks are present, but those notebooks currently have no analysis cells.
