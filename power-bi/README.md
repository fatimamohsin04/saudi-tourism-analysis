# Power BI import

These are import and measure files, not a finished Desktop report. They have not been executed in Power BI Desktop.

Create a text parameter named `TourismCsvPath` pointing to `data/tourism.csv`. Paste `import.pq` into a blank query and name it `Tourism`. Create the measures in `measures.dax`. Use a single-select quarter slicer and format the occupancy and employment-share measures as percentages. The measures intentionally return blank for multiple quarters because summing a stock or an occupancy percentage would be misleading.

For a trend chart, put quarter on the horizontal axis and the source occupancy columns on the vertical axis. Set summarization to average within each quarter, which contains exactly one row. Compare the first and last quarters with `outputs/metrics.json`. Save a `.pbix` only after checking those results in Desktop.
