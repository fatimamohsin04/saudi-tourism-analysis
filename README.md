# Saudi tourism establishments

An analysis of national hotel occupancy and tourism employment from Q1 2024 to Q1 2025. The question is whether accommodation types and employment moved together over this period.

## Run

Requires Python 3.10 or later. There are no Python packages to install.

```sh
python analysis.py
python -m unittest -v
```

Open `outputs/dashboard.html` in a browser. Choose a measure to change the chart and read the underlying values in the table. `reports/findings.md` contains the interpretation and limits. `outputs/tourism.sqlite` and `queries.sql` show the SQL calculation.

For the optional pandas checks and chart, install the pinned packages and run:

```sh
python -m pip install -r requirements.txt
python explore.py
```

![Occupancy and employment](outputs/occupancy-employment.png)

## Data

The CSV is transcribed from GASTAT's Q1 2025 tourism establishments publication. `data/sources.json` records the link and figure references. This is a historical study. It does not claim to contain the latest available release.

Each row is one national quarter. Employee counts are stocks. Occupancy columns are percentages and stay columns are nights. `saudi_share_pct` divides Saudi employees by total employees. A difference between occupancy percentages is reported in percentage points.

## Files to review

- `analysis.py`: validation, derived measures and report generation.
- `queries.sql`: quarter-on-quarter changes using `LAG` and a guarded denominator.
- `outputs/tourism.xlsx`: editable source and comparison formulas.
- `power-bi/`: import query, measures and model instructions. No Power BI Desktop report is included.
- `test_analysis.py`: source control totals and failure cases.

The workbook is a separate Excel analysis of the same CSV. To change its five-quarter comparison, replace the five data rows on its Source sheet with the matching quarters. The formulas and chart update from those cells. A longer series needs the comparison and chart ranges extended. Browser charts and CSV outputs refresh when `analysis.py` runs.
