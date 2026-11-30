# Beginner quick start — Amazon India

1. Open this folder in VS Code.
2. Create and activate `.venv`, then install `requirements.txt`.
3. Copy `.env.example` to `.env` and enter your local MySQL credentials. Do not share `.env`.
4. Execute `sql/mysql/01_create_database.sql` in MySQL Workbench.
5. Run `python -m src.load_data` in the VS Code terminal.
6. Execute `sql/mysql/02_build_warehouse.sql` in Workbench.
7. Execute `sql/mysql/analytics/01_views.sql` in Workbench.
8. Execute `sql/mysql/analytics/02_sql_quality_tests.sql` in Workbench.
9. Run `python -m src.quality_checks`.
10. Run `python -m src.sql_quality_checks`.
11. Run `python -m pytest -v`.
12. Run `python -m src.validate_kpis`.
13. Run `python -m src.export_quality_excel`.
14. Follow `powerbi/POWER_BI_DASHBOARD_GUIDE.md` to refresh and validate the report.
