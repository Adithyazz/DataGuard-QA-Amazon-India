# Software Testing and Data Quality — Amazon India project guide

## 1. Testing foundations

Software testing checks whether a system meets its requirements. In this project, the system should read the Amazon sales CSV, validate its values, load records into MySQL, build reporting views and produce accurate Excel and Power BI results.

- Requirement: what the solution must do.
- Acceptance criteria: measurable condition for accepting the requirement.
- Test scenario: high-level situation to test.
- Test case: preconditions, steps and expected result.
- Actual result: what happened during execution.
- Defect: difference between expected and actual behaviour.

## 2. SDLC and STLC

SDLC phases illustrated by this project:

1. Requirement analysis — define the sales and data-quality reporting needs.
2. Design — plan CSV → Python → MySQL → Power BI/Excel.
3. Development — implement loaders, validations, SQL views and reports.
4. Testing — execute pytest, SQL checks and KPI reconciliation.
5. Deployment — publish source and documentation to GitHub; refresh and save the PBIX.
6. Maintenance — investigate data defects and update rules.

STLC: requirement analysis, test planning, test design, test environment/data setup, test execution, defect reporting/retesting and test closure.

## 3. Defect life cycle

Typical flow:

`New → Assigned → Open → In Progress → Fixed → Retest → Closed`

If the fix fails retesting, reopen the defect. Record steps to reproduce, expected result, actual result, severity, priority and evidence. `python -m src.bug_injector` creates ten sample defects and a Jira-ready CSV.

## 4. Test examples

| Requirement | Scenario | Expected result |
|---|---|---|
| CSV can be loaded | Run the ETL with the supplied CSV | Source records are loaded to staging |
| Required values are present | Remove an Order ID in a test copy | Validator reports missing Order ID |
| Date is valid | Replace a date with invalid text | Validator rejects the sample |
| Quantity is valid | Set quantity to -1 or 1.5 | Validator rejects the sample |
| Amount is valid | Set supplied amount to text or a negative number | Validator rejects the sample |
| Currency is consistent | Change INR to USD in a test copy | Validator rejects the sample |
| Revenue is accurate | Compare staging and warehouse sums | Reconciliation difference is zero |
| Dashboard is accurate | Compare Power BI view KPI with MySQL | Values match |

## 5. Six data-quality dimensions

| Dimension | Meaning | Amazon project example |
|---|---|---|
| Completeness | Required information exists | Order ID, date and status are present |
| Accuracy | Values and calculations match the source | Staging revenue reconciles with warehouse revenue |
| Consistency | Values follow expected business rules | Currency INR and country IN when supplied |
| Uniqueness | Duplicate records/keys are identified | Duplicate source index or exact duplicate rows |
| Validity | Values follow accepted formats/ranges | Date parses; quantity is a non-negative whole number |
| Timeliness | Data is current for reporting needs | Latest order date is reported |

The file is a static historical dataset. A currentness SLA cannot be inferred from it; define a business freshness target before asserting a timeliness pass/fail.

## 6. SQL concepts

- `SELECT` retrieves records.
- `WHERE` filters records.
- `JOIN` combines warehouse dimensions with sales facts.
- `GROUP BY` groups by status, category or state.
- `COUNT`, `SUM` and `AVG` calculate metrics.
- Reconciliation compares source and warehouse values.

Practice: `sql/mysql/analytics/03_sql_practice_and_reconciliation.sql`.

## 7. Excel and Power BI

Generate the Excel workbook with `python -m src.export_quality_excel`. Use it to review quality results, requirements, scenarios, test cases and defects.

Power BI uses MySQL views created by `sql/mysql/analytics/01_views.sql`. Use the DAX measures and dashboard guide under `powerbi/`. Always reconcile Total Revenue against MySQL before publishing.

## 8. Honest limitations

This dataset is not a live Amazon feed. It does not include normalized customer IDs, product IDs or seller IDs. Do not invent those relationships. The Power BI report must be refreshed and saved in Power BI Desktop on the target machine.
