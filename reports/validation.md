# Validation

Checked 14 Oct 2026.

`python -m unittest -v` passed all 3 checks. The pipeline and optional pandas/matplotlib script both ran successfully.

The source endpoints reconcile to 944,299 and 983,253 employees. Hotel occupancy changes by 2.1 percentage points and apartment/other-facility occupancy by -3.8 points. Chart values were checked against the rendered publication. The pandas endpoint calculations agree with the main pipeline.

The browser dashboard was opened in Microsoft Edge and its filter changed. The displayed table updated, and no JavaScript page errors occurred.

The Excel workbook was recalculated and an input was changed, checked and restored before export. Saved formulas, sheet and chart counts were inspected. No saved formula-error cells were found. The workbook's sheets were rendered and inspected for clipped text and broken charts.

Native Microsoft Excel and Power BI Desktop were not used. The Power BI files are an unexecuted import kit. They do not establish a completed Power BI report.
