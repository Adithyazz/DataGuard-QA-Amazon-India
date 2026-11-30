# Validation performed on the supplied project copy

- Dataset: Amazon Sale Report.csv, 128,976 rows, 21 columns.
- Python test suite: 13 passed, 1 skipped. The skipped test is a MySQL integration test and needs the user's local MySQL database.
- CSV quality checks: 13 PASS, 2 FAIL. The failures are real source-data findings: 7,800 missing currency values and 168 exact duplicate rows. These are reported, not silently deleted or filled.
- Defect injection: all 10 intentionally defective samples were detected.
- Excel report: generated with 9 sheets.
- MySQL warehouse, SQL views and Power BI refresh: not executed in this isolated packaging environment. They must be verified against the user's local MySQL Server and Power BI Desktop before publishing.
- Existing PBIX file is retained as a starting artifact; final data-source refresh and save must be completed in Power BI Desktop.
