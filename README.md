# DataGuard QA — Amazon India Sales Data Quality & Testing Platform

A practical software-testing and data-quality project built around the **Amazon Sale Report** public dataset.

## Project outcome

DataGuard QA validates Amazon India sales records, loads them into MySQL 8, builds an analytics warehouse, runs SQL and Python quality checks, reconciles dashboard KPIs, and produces Excel reporting for testers.

```text
Amazon Sale Report.csv
        |
        v
Python + Pandas validation / ETL
        |
        v
MySQL 8 staging: stg_amazon_sales
        |
        v
MySQL warehouse: dimensions + fact_amazon_sales
        |
        +---- SQL quality tests + KPI reconciliation
        |
        +---- Power BI dashboard
        |
        +---- Excel test and data-quality report
```

## Dataset

Included file: `data/raw/Amazon Sale Report.csv`

- 128,976 rows and 21 source columns in the supplied copy.
- Amazon India sales report fields include order ID, date, status, fulfilment, sales channel, category, quantity, amount, city, state and country.
- Monetary values are in INR when supplied; missing amounts and shipping fields are present in the source and are reported rather than silently fabricated.
- This is a static public dataset, not a live Amazon API or Amazon production database.

## Technology

Python, Pandas, MySQL 8, SQLAlchemy, PyMySQL, pytest, Microsoft Excel, Power BI, Jira-ready CSV and GitHub Actions.

API testing and API automation are intentionally outside this project's scope.

## Quick start (Windows)

1. Install Python 3.11+, MySQL Server 8, MySQL Workbench and Power BI Desktop.
2. Extract this ZIP and open the `dataguard-qa` folder in VS Code.
3. Open a terminal in that folder and run:

```bat
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

4. Copy `.env.example` to `.env`. Enter your own MySQL password in `.env` only. Never commit or share `.env`.
5. In MySQL Workbench, open and execute `sql/mysql/01_create_database.sql`.
6. Load the CSV into MySQL:

```bat
python -m src.load_data
```

7. In MySQL Workbench, execute these scripts in order:
   - `sql/mysql/02_build_warehouse.sql`
   - `sql/mysql/analytics/01_views.sql`
   - `sql/mysql/analytics/02_sql_quality_tests.sql`
8. Run Python checks:

```bat
python -m src.quality_checks
python -m src.sql_quality_checks
python -m pytest -v
python -m src.validate_kpis
python -m src.export_quality_excel
```

9. Open `reports/DataGuard_QA_Quality_Report.xlsx` in Excel.

### Important: if you previously created an older staging table

The current ETL uses `if_exists="replace"` for `stg_amazon_sales` so the staging table is rebuilt with the current Amazon source columns. Do not manually create a different `stg_amazon_sales` structure before running the ETL. The warehouse tables are created by `01_create_database.sql`.

## Power BI

The `powerbi/` folder contains the exact Amazon PBIX uploaded by the user, a DAX measure pack, a report design guide, a theme file, and MySQL connection instructions. The PBIX currently contains one page and one Total Revenue card; the full multi-visual dashboard still requires local authoring/verification in Power BI Desktop.

See:
- `powerbi/POWER_BI_DASHBOARD_GUIDE.md`
- `powerbi/amazon_sales_dax_measures.dax`
- `powerbi/MYSQL_CONNECTION_GUIDE.md`

**Validation requirement:** open the included PBIX in Power BI Desktop, refresh the MySQL source, add/verify the visuals specified in `powerbi/POWER_BI_DASHBOARD_GUIDE.md`, compare Total Revenue with `python -m src.validate_kpis`, and save the final `.pbix`. The uploaded PBIX currently contains one page and one Total Revenue card, so it is not yet the finished multi-visual dashboard.

## Excel report

Run `python -m src.export_quality_excel`. The workbook includes a summary, requirement mapping, test scenarios, test cases, quality results, data-quality definitions, KPI reconciliation and defect log. Fill in execution status and actual results as you execute the test cases.

## Defect demonstration and Jira

Run `python -m src.bug_injector` to create ten defective CSV samples under `data/bug_samples/`, a detection report and a Jira-import-ready CSV under `reports/`. Original source data is not modified.

## Publishing checklist

- [ ] Remove local credentials from `.env`; keep `.env` ignored by Git.
- [ ] Run pytest and record the actual result.
- [ ] Run Python and MySQL quality checks against your configured database.
- [ ] Reconcile Power BI KPIs with MySQL.
- [ ] Refresh and save the PBIX in Power BI Desktop.
- [ ] Review the Excel report and Jira defect records.
- [ ] Add a project screenshot and update the GitHub repository description.
- [ ] Do not claim API testing, Playwright, Selenium or Postman experience; they are not implemented here.

## Project limitations

This dataset represents one Amazon India sales report with order-level sales rows, not a normalized multi-table Amazon operational database. The source does not provide a product ID, customer ID or a complete order-item relational model. Product analysis therefore uses the available `Category` field and location analysis uses shipping city/state. Amounts can be missing in the source; these are tracked as data-quality findings.
