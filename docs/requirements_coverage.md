# Job-description requirement coverage — DataGuard QA

| Job requirement | Evidence in this project | Status / honest boundary |
|---|---|---|
| Software testing concepts, SDLC and defect life cycle | `docs/software_testing_and_data_quality.md` | Learning guide and practical project examples |
| Requirements and acceptance criteria | Excel Requirements sheet | Included |
| Test scenarios and test cases | Excel Test Scenarios and Test Cases sheets | Included; execute and record actual results |
| SQL filters, joins, aggregations and reconciliation | `sql/mysql/analytics/03_sql_practice_and_reconciliation.sql` | Amazon schema examples |
| Completeness, accuracy, consistency, uniqueness, validity and timeliness | Python checks, SQL checks and Excel DQ guide | Included; freshness SLA must be agreed before timeliness can be pass/fail |
| Testing data pipelines, reports and dashboards | Python ETL, MySQL warehouse, Power BI views | Included; local MySQL and PBIX refresh must be verified |
| Analytical investigation and defect documentation | Bug injector, reports and Jira CSV | Included |
| Excel test data, analysis and quality-status reporting | `src/export_quality_excel.py` | Included |
| Jira or equivalent defect tracking | `jira/` templates and generated import CSV | Import into your own Jira project |
| Python scripting | `src/` and `tests/` | Included |
| Reporting / visualization tool | Power BI | PBIX refresh and final save require Power BI Desktop |
| Test automation tools / frameworks | pytest | Python test automation included |

## Intentionally excluded

- API testing and API automation, as requested.
- Postman, Playwright and Selenium are not claimed as implemented.
- No claim of hands-on Azure DevOps or Agile team employment experience is made.

## Dataset boundaries

The included Amazon Sale Report CSV has one sales-report row structure. It does not contain normalized customer, seller or product identifiers. The warehouse uses available fields only: order, date, category/size and shipping location.
