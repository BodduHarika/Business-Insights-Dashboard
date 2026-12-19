# Business Insights – Enterprise Business Intelligence Dashboard

## Scope
This is a newly generated, AI-assisted reference implementation using synthetic/demo data. It is not a copy of historical work or proof that the candidate personally completed the original project. Actual original assets, dates, authorship, verification and metrics should be supplied separately.

## What it does
Developed a Business Intelligence and Business Analytics demo using Python and SQL, with Data Modelling, Database Design and a Snowflake Schema example. Applied Data Analysis, Revenue Analysis, Trend Analysis, Data Transformation, Data Visualization and KPI Reporting to synthetic finance, sales, marketing and supply-chain records. Included Power BI import material, Power Query starter and DAX measures for revenue, profit and margin.

## Run
Python 3.10+ recommended. From this folder:
```bash
python -m pip install -r requirements.txt
python main.py
```
Open outputs/dashboard.html in a web browser. The generated PNGs and dashboard preview are visual outputs from the demonstration. Use outputs/data.csv and sql/queries.sql for data inspection; queries are executed against outputs/data.sqlite. Import kit in powerbi/ is for Power BI Desktop, not a PBIX report.

## Files
- main.py: data generator, processing, analysis and dashboard specification
- common.py: SQLite, CSV, plotting and HTML export
- outputs/: generated dataset, database, charts, HTML, metrics, screenshot
- sql/queries.sql: executable SQLite queries
- powerbi/: import instructions, DAX and Power Query starter
- PORTAL_ENTRY.md: description and exact mapped skills
- DEMO_REPORT.pdf: evidence of this new demonstration, not historical certification

## Limitations
Synthetic data and simplified models are educational only. Optional integrations, if any, require their own dependencies and are not covered by the core run. Review and understand code and replace demo inputs with legitimate original assets before representing the work as your own.
