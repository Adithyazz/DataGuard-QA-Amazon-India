# Power BI ↔ MySQL connection guide

1. Ensure MySQL Server 8 is running and the `dataguard` database has been loaded.
2. Execute `sql/mysql/analytics/01_views.sql` in MySQL Workbench.
3. In Power BI Desktop choose **Get data → MySQL database**.
4. Server: `127.0.0.1:3306`; Database: `dataguard`.
5. Select Database authentication and enter the MySQL username/password you configured locally.
6. In Navigator select `vw_amazon_sales_clean` and, optionally, `vw_monthly_sales`, `vw_revenue_summary`, `vw_sales_by_state`, and `vw_top_categories`.
7. Load the data. If prompted, install the official MySQL Connector/NET provider compatible with your Power BI Desktop installation.
8. Refresh and compare KPIs with `python -m src.validate_kpis`.
9. Save the PBIX.

Never put the MySQL password into a screenshot, README or GitHub repository. The `.env` file is for Python only; Power BI stores its own data-source credentials locally.
