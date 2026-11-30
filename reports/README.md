Generated outputs are intentionally ignored by Git:
- data_quality_report.html
- DataGuard_QA_Quality_Report.xlsx
- junit.xml

Generate with `python -m src.quality_checks`, `python -m src.export_quality_excel`,
and `python -m pytest --junitxml=reports/junit.xml`.
