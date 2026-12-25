
# Sales Data Engineering Pipeline | Databricks

An end-to-end Data Engineering portfolio project demonstrating a **Bronze → Silver → Gold** data pipeline using Databricks, Python, pandas, Apache Spark, Delta Lake and SQL.

The project covers data ingestion, cleaning, transformation, workflow orchestration and interactive sales analytics.

> **Dataset:** 50 synthetic sales records. This is an educational portfolio project designed to demonstrate practical Data Engineering concepts.

## Architecture

```text
Synthetic Sales Data (CSV)
         |
         v
BRONZE
Raw CSV in Unity Catalog Volume
         |
         v
SILVER
Data cleaning with Python and pandas
Conversion to Spark DataFrame
Storage as Delta table
         |
         v
GOLD
SQL aggregation of monthly sales
Storage as Delta table
         |
         v
ANALYTICS
Databricks Dashboard
Monthly Revenue | Revenue by City
```

The Silver and Gold processing steps are orchestrated through a **Databricks Job** with sequential task dependencies.

A daily execution schedule was configured, and the original workflow was successfully executed.

## Technology Stack

| Technology | Application |
|---|---|
| Databricks | Data processing, notebooks and workflow orchestration |
| Python and pandas | Data ingestion, cleaning and transformation |
| Apache Spark / PySpark | Spark DataFrame creation and Delta table storage |
| SQL | Data aggregation and sales analytics |
| Delta Lake | Storage of Silver and Gold tables |
| Unity Catalog | Data organization and table management |
| Databricks Jobs | Automated, dependent pipeline tasks |
| Databricks AI/BI Dashboards | Data visualization |

## Data Processing

### 1. Bronze Layer — Data Ingestion

The original CSV dataset contains **50 sales records**.

The raw file is stored in a Databricks Unity Catalog Volume:

`workspace.default.verkaufsdaten_raw`

The source data is preserved for subsequent processing.

### 2. Silver Layer — Data Cleaning

Python and pandas are used to prepare the sales data.

The cleaning process includes:

- Removing exact duplicate records.
- Replacing missing city values with `Unbekannt`.
- Standardizing city names.
- Identifying invalid and missing quantities.
- Replacing missing quantities with the median.
- Replacing missing unit prices with the median.
- Replacing missing discounts with 0%.
- Excluding records with non-positive prices or invalid discounts.
- Converting data types for further processing.

The revenue of each transaction is calculated using:

```python
umsatz_eur = menge * einzelpreis_eur * (1 - rabatt_prozent / 100)
```

The processed DataFrame is converted into a Spark DataFrame and saved as a Delta table:

`workspace.default.verkaufsdaten_silver`

**Processing result:** 50 original records → 47 cleaned records.

### 3. Gold Layer — Business Analytics

SQL is used to aggregate the cleaned transaction data into monthly business metrics.

The Gold table contains:

- `monat` — Sales month
- `anzahl_bestellungen` — Number of orders
- `gesamtumsatz_eur` — Total monthly revenue
- `durchschnittlicher_bestellwert_eur` — Average order value

The results are stored in:

`workspace.default.verkaufsdaten_gold`

**Processing result:** 8 monthly summary records.

### 4. Workflow Orchestration

The processing workflow is implemented using Databricks Jobs.

```text
Silver Cleaning Task
        |
        v
Gold Aggregation Task
```

The Gold task depends on successful completion of the Silver task.

The original pipeline was executed successfully, and a daily schedule was configured.

## Results

The sales dashboard provides two visual analyses.

### Monthly Revenue

The following chart displays the monthly revenue from January to August 2026.

![Monthly revenue development](screenshots/monthly_revenue.png)

The synthetic dataset shows a particularly strong increase in revenue in August.

### Revenue by City

The following chart compares total revenue across different cities.

![Revenue by city](screenshots/sales_by_city.png)

Darmstadt generates the highest revenue within the sample dataset, followed by Frankfurt.

These visualizations were created in Databricks and are included as screenshots to make the project results accessible without a Databricks account.

## Project Structure

```text
databricks-sales-data-pipeline/
|
|-- README.md
|
|-- data/
|   |-- sample_sales.csv
|
|-- notebooks/
|   |-- 01_Silver_Cleaning.py
|   |-- 02_Gold_Monthly_Revenue.sql
|   |-- 03_Analysis_Queries.sql
|
|-- screenshots/
    |-- monthly_revenue.png
    |-- sales_by_city.png
```

## How to Run the Project

1. Set up a Databricks workspace with access to Unity Catalog.
2. Upload `data/sample_sales.csv` to a Unity Catalog Volume using the filename `data_engineering_50_verkaufsdaten.csv`.
3. Import and run `notebooks/01_Silver_Cleaning.py` to generate the Silver table.
4. Execute `notebooks/02_Gold_Monthly_Revenue.sql` to generate the Gold table.
5. Run `notebooks/03_Analysis_Queries.sql` for additional sales analysis.
6. Create the dashboard using the resulting tables.
7. Optionally configure a Databricks Job to orchestrate Silver and Gold processing.

## Validation and Limitations

### Successful Silver Pipeline Validation

The refactored Silver script was successfully executed in Databricks using a separate test table:

`workspace.default.verkaufsdaten_silver_test`

**Validation results:**

| Metric | Result |
|---|---:|
| Original sales records | 50 |
| Cleaned Silver records | 47 |
| Records saved to the test Delta table | 47 |
| Missing values in revenue-related columns | 0 |
| Remaining missing product ratings | 4 |

The test confirmed that the refactored Python code could process the source CSV and persist the cleaned records as a Delta table without overwriting the original Silver table.

### Pipeline Validation

The original Databricks workflow was also executed successfully.

Both tasks completed without errors:

- Silver data cleaning
- Gold monthly aggregation

### Current Limitations

- The pipeline processes a static CSV dataset rather than incrementally ingesting new files.
- The Silver table is overwritten during each execution.
- The Gold table is recreated during each execution.
- The dataset is synthetic and does not contain real customer information.
- The refactored Silver script has been validated separately; the complete scheduled workflow has not yet been rerun with the refactored script.

## Future Improvements

- Implement incremental data ingestion.
- Introduce automated data-quality tests.
- Add schema validation and error logging.
- Export the Databricks Job configuration.
- Evaluate the pipeline with larger datasets.

## Project Purpose

This project was developed to apply Data Engineering concepts in a practical environment, including data preparation, Delta Lake storage, SQL-based analytics, workflow automation and business-oriented visualization.

It serves as a portfolio project for **Working Student opportunities in Data Engineering, Data Analytics and Business Intelligence**.
