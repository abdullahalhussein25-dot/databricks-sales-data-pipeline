# Sales Data Engineering Pipeline | Databricks

A portfolio project demonstrating a **Bronze → Silver → Gold** analytics workflow in Databricks, including data quality checks, Delta Lake tables, SQL aggregations, a scheduled multi-task job, and a sales dashboard.

> **Dataset:** Small, synthetic sales dataset (50 input rows). This is an educational project, not a production-scale benchmark.

## Architecture

```text
Synthetic sales CSV (50 rows)
         |
         v
Bronze / Unity Catalog Volume (raw CSV)
         |
         v
Silver: Python + pandas cleaning -> Spark DataFrame -> Delta table (47 rows)
         |
         v
Gold: SQL monthly aggregation -> Delta table (8 months)
         |
         v
Databricks Dashboard: monthly revenue and revenue by city
```

A Databricks Job orchestrates the Silver and Gold notebooks in sequence and was tested with successful task runs. A daily schedule was configured in the Databricks UI.

## Technologies

- **Databricks** and **Unity Catalog** — notebooks, managed volume, tables and job orchestration
- **Python** and **pandas** — CSV ingestion, data quality handling and feature preparation
- **Apache Spark / PySpark** — conversion to a Spark DataFrame and writing Delta tables
- **Delta Lake** — persisted Silver and Gold tables
- **SQL** — monthly revenue aggregation and analysis queries
- **Databricks AI/BI Dashboards** — visualizations

## Data transformations

The Silver processing logic:
1. Removes exact duplicate rows.
2. Fills missing city values and standardizes city capitalization.
3. Treats negative quantities as invalid and imputes missing quantities with the median.
4. Fills missing unit prices with the median and missing discounts with 0%.
5. Removes rows with non-positive prices or discounts outside 0–100%.
6. Calculates `umsatz_eur = menge * einzelpreis_eur * (1 - rabatt_prozent / 100)` and converts data types.
7. Writes a Delta table to `workspace.default.verkaufsdaten_silver`.

The Gold query groups Silver transactions by month, calculating order count, total revenue and average order value. It saves results to `workspace.default.verkaufsdaten_gold`.

**Observed run:** 50 input rows → 47 Silver rows → 8 monthly Gold rows. Missing `bewertung` values are retained because the shown revenue analysis does not depend on them.

## Results

### Monthly revenue

![Monthly sales revenue line chart](screenshots/monthly_revenue.png)

### Revenue by city

![Revenue by city bar chart](screenshots/sales_by_city.png)

The dashboard identifies a strong increase in the monthly revenue for August and shows the distribution of sales revenue among cities. These screenshots document real Databricks dashboard visuals for the synthetic dataset.

## Project files

```text
.
├── README.md
├── notebooks/
│   ├── 01_Silver_Cleaning.py
│   ├── 02_Gold_Monthly_Revenue.sql
│   └── 03_Analysis_Queries.sql
├── data/
│   └── sample_sales.csv
└── screenshots/
    ├── monthly_revenue.png
    └── sales_by_city.png
```

## Running in Databricks

1. Upload `data/sample_sales.csv` into the Unity Catalog volume `workspace.default.verkaufsdaten_raw` under the filename `data_engineering_50_verkaufsdaten.csv` (or update `SOURCE_CSV` in the Silver script).
2. Import `notebooks/01_Silver_Cleaning.py` as a Python notebook and run it using a Databricks Spark session.
3. Import and run `notebooks/02_Gold_Monthly_Revenue.sql` as a SQL notebook.
4. Optionally run `notebooks/03_Analysis_Queries.sql` and create visualizations in the dashboard UI.
5. For automation, configure a Databricks Job with two dependent notebook tasks: **Silver → Gold**.

**Important:** The cleaned GitHub version of the Silver script was refactored from the working notebook and has **not yet been independently rerun against the Databricks source file**. The success of the original scheduled pipeline does not constitute a test of the refactored script. In the Silver script, `mode("overwrite")` replaces the Silver table on every run. The Gold script uses `CREATE OR REPLACE TABLE` similarly.

## Scope and next improvements

- Extend ingestion to new incremental files instead of reprocessing the same CSV each day.
- Add reusable data-quality tests and schema checks.
- Export a workflow/job configuration for reproducibility.
- Build larger datasets to demonstrate distributed Spark processing.

**Note:** All example sales data is synthetic; screenshots do not expose Databricks login details or tokens.
