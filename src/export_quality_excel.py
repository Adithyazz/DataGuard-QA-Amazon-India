"""Create an Excel workbook for Amazon India sales data quality and testing."""

from pathlib import Path
import pandas as pd
from src.quality_checks import run_quality_checks

ROOT = Path(__file__).resolve().parent.parent
REPORTS = ROOT / "reports"
RAW = ROOT / "data" / "raw"


def build_requirement_sheets():

    requirements = pd.DataFrame([
        ["REQ-01", "Load Amazon India sales CSV", "CSV file exists and can be read", "ETL / Functional"],
        ["REQ-02", "Validate required columns", "All required columns are present", "Data quality"],
        ["REQ-03", "Validate mandatory fields", "Order ID, Date, Status, Qty and currency are populated", "Completeness"],
        ["REQ-04", "Identify duplicate records", "Duplicate complete rows are reported", "Uniqueness"],
        ["REQ-05", "Validate dates and quantities", "Dates are valid and quantities are whole non-negative numbers", "Validity"],
        ["REQ-06", "Validate monetary values", "Supplied Amount values are numeric and non-negative", "Validity"],
        ["REQ-07", "Validate Indian sales consistency", "Currency is INR and country is IN", "Consistency"],
        ["REQ-08", "Generate Excel quality report", "Workbook contains quality results and test documentation", "Reporting"],
        ["REQ-09", "Detect seeded data defects", "Known defective records are rejected or reported", "Negative testing"],
        ["REQ-10", "Report latest sales date", "Latest valid source date is displayed", "Timeliness"],
    ], columns=["Requirement ID", "Requirement", "Acceptance Criteria", "Test Type"])

    scenarios = pd.DataFrame([
        ["TS-01", "ETL", "Verify the Amazon CSV file is available", "File exists and can be read"],
        ["TS-02", "Completeness", "Check mandatory fields", "Missing required values are reported"],
        ["TS-03", "Uniqueness", "Check completely duplicated rows", "Duplicate row count is reported"],
        ["TS-04", "Validity", "Check date values", "Invalid dates are reported"],
        ["TS-05", "Validity", "Check quantity values", "Invalid quantities are reported"],
        ["TS-06", "Validity", "Check amount values", "Invalid supplied amounts are reported"],
        ["TS-07", "Consistency", "Check currency and country", "Unexpected values are reported"],
        ["TS-08", "Timeliness", "Identify latest sales date", "Latest valid date is displayed"],
        ["TS-09", "Defect testing", "Inject known data defects", "Seeded defects are detected"],
        ["TS-10", "Excel reporting", "Generate quality workbook", "Workbook contains required sheets"],
    ], columns=["Scenario ID", "Area", "Test Scenario", "Expected Result"])

    cases = pd.DataFrame([
        ["TC-01", "REQ-01", "Positive", "Amazon CSV is available", "Run the file quality check", "CSV is found and read", "To Execute", "", ""],
        ["TC-02", "REQ-02", "Negative", "CSV is available", "Remove a required column", "Missing column is reported", "To Execute", "", ""],
        ["TC-03", "REQ-03", "Negative", "CSV is available", "Create a blank Order ID", "Missing Order ID is reported", "To Execute", "", ""],
        ["TC-04", "REQ-04", "Negative", "CSV is available", "Duplicate a complete row", "Duplicate row is detected", "To Execute", "", ""],
        ["TC-05", "REQ-05", "Negative", "CSV is available", "Enter an invalid date", "Invalid date is reported", "To Execute", "", ""],
        ["TC-06", "REQ-05", "Negative", "CSV is available", "Enter a negative quantity", "Invalid quantity is reported", "To Execute", "", ""],
        ["TC-07", "REQ-06", "Negative", "CSV is available", "Enter a negative amount", "Invalid amount is reported", "To Execute", "", ""],
        ["TC-08", "REQ-07", "Negative", "CSV is available", "Change currency from INR", "Unexpected currency is reported", "To Execute", "", ""],
        ["TC-09", "REQ-08", "Positive", "Quality checks are available", "Run Excel report generator", "Workbook is created", "To Execute", "", ""],
        ["TC-10", "REQ-10", "Positive", "CSV is available", "Review latest valid sales date", "Latest date is displayed", "To Execute", "", ""],
    ], columns=["Test Case ID", "Requirement ID", "Test Type", "Preconditions", "Test Steps", "Expected Result", "Execution Status", "Actual Result", "Defect ID"])

    glossary = pd.DataFrame([
        ["Completeness", "Required information is present.", "Count missing or blank values in mandatory columns.", "Missing mandatory values are reported."],
        ["Accuracy", "Data correctly represents the source value.", "Review sample records and compare calculated totals.", "Values agree with the source data."],
        ["Consistency", "Values follow expected business rules.", "Check currency and shipping country.", "Currency is INR and country is IN."],
        ["Uniqueness", "Duplicate records are identified.", "Use duplicated() to identify repeated complete rows.", "Duplicate rows are reported."],
        ["Validity", "Values follow accepted formats and ranges.", "Check dates, quantities and monetary values.", "Invalid values are reported."],
        ["Timeliness", "The latest available data date is visible.", "Find the maximum valid sales date.", "Latest valid date is reported."],
    ], columns=["Dimension", "Meaning", "Project Check", "Expected Outcome"])

    defect_cols = [
        "Issue Key", "Summary", "Steps to Reproduce",
        "Expected Result", "Actual Result", "Severity",
        "Priority", "Status", "Environment", "Evidence"
    ]

    bug_file = REPORTS / "jira_defects_import.csv"
    if bug_file.exists():
        defects = pd.read_csv(bug_file)
    else:
        defects = pd.DataFrame(columns=defect_cols)

    test_data = pd.DataFrame([
        ["TD-01", "Valid record", "Order ID present; Qty=1; Amount=100.00", "Positive", "Record passes applicable checks"],
        ["TD-02", "Missing Order ID", "Order ID is blank", "Negative", "Mandatory field check reports the issue"],
        ["TD-03", "Invalid date", "Date contains an invalid date", "Negative", "Date validation reports the issue"],
        ["TD-04", "Negative quantity", "Qty=-1", "Negative", "Quantity validation reports the issue"],
        ["TD-05", "Non-numeric quantity", "Qty=abc", "Negative", "Quantity validation reports the issue"],
        ["TD-06", "Negative amount", "Amount=-50.00", "Negative", "Amount validation reports the issue"],
        ["TD-07", "Invalid currency", "currency=USD", "Negative", "Currency validation reports the issue"],
        ["TD-08", "Invalid country", "ship-country=US", "Negative", "Country validation reports the issue"],
    ], columns=["Test Data ID", "Purpose", "Sample Input / Condition", "Test Data Type", "Expected Result"])

    reconciliation = pd.DataFrame([
        ["Total source records", "Number of rows in Amazon Sale Report.csv", "CSV quality report row_count", "Compare source row count with quality results", "Source check"],
        ["Missing mandatory values", "Count blank mandatory source fields", "Quality Results mandatory field checks", "Compare missing-value counts", "Source check"],
        ["Duplicate rows", "Count completely duplicated source rows", "Quality Results duplicate_rows", "Compare duplicate counts", "Source check"],
        ["Latest sales date", "Maximum valid Date in source CSV", "Quality Results latest_timestamp", "Compare latest valid dates", "Source check"],
        ["Revenue observation", "Sum available Amount values", "Excel or Power BI calculated amount total", "Compare using the same missing-value rules", "Pending analysis"],
    ], columns=["Metric", "Source Calculation", "Target Calculation", "How to Verify", "Current Status"])

    return requirements, scenarios, cases, glossary, defects, test_data, reconciliation


def main():

    REPORTS.mkdir(exist_ok=True)

    # Run CSV-based quality checks.
    results = run_quality_checks(RAW)
    results.to_csv(REPORTS / "quality_results.csv", index=False)

    requirements, scenarios, cases, glossary, defects, test_data, reconciliation = build_requirement_sheets()

    passed = int((results["status"] == "PASS").sum())
    failed = int((results["status"] == "FAIL").sum())
    total = len(results)

    source_file = RAW / "Amazon Sale Report.csv"
    latest_timestamp = "Not available"
    row_count = 0

    if source_file.exists():
        source = pd.read_csv(source_file, dtype="string")
        row_count = len(source)

        if "Date" in source.columns:
            dates = pd.to_datetime(
                source["Date"],
                format="mixed",
                errors="coerce"
            )
            if dates.notna().any():
                latest_timestamp = str(dates.max())

    summary = pd.DataFrame([
        ["Source dataset", "Amazon India Sales"],
        ["Source file", "Amazon Sale Report.csv"],
        ["Total source records", row_count],
        ["Quality checks executed", total],
        ["Checks passed", passed],
        ["Checks failed", failed],
        ["Pass rate", f"{(passed / total * 100):.1f}%" if total else "0%"],
        ["Latest sales date", latest_timestamp],
    ], columns=["Metric", "Result"])

    dimensions = results.copy()

    with pd.ExcelWriter(
        REPORTS / "DataGuard_QA_Quality_Report.xlsx",
        engine="openpyxl"
    ) as writer:

        summary.to_excel(writer, sheet_name="Summary", index=False)
        requirements.to_excel(writer, sheet_name="Requirements", index=False)
        scenarios.to_excel(writer, sheet_name="Test Scenarios", index=False)
        cases.to_excel(writer, sheet_name="Test Cases", index=False)
        dimensions.to_excel(writer, sheet_name="Quality Results", index=False)
        glossary.to_excel(writer, sheet_name="Data Quality Guide", index=False)
        defects.to_excel(writer, sheet_name="Defect Log", index=False)
        reconciliation.to_excel(writer, sheet_name="KPI Reconciliation", index=False)
        test_data.to_excel(writer, sheet_name="Test Data", index=False)

        # Format all worksheets for readability.
        from openpyxl.styles import Font, PatternFill, Alignment
        from openpyxl.utils import get_column_letter

        workbook = writer.book

        for ws in workbook.worksheets:
            ws.freeze_panes = "A2"
            ws.auto_filter.ref = ws.dimensions

            for cell in ws[1]:
                cell.font = Font(bold=True, color="FFFFFF")
                cell.fill = PatternFill("solid", fgColor="1F4E78")
                cell.alignment = Alignment(wrap_text=True, vertical="center")

            ws.row_dimensions[1].height = 30

            for column in ws.columns:
                values = [len(str(cell.value or "")) for cell in column]
                width = min(max(max(values, default=10) + 2, 14), 48)
                ws.column_dimensions[get_column_letter(column[0].column)].width = width

            for row in ws.iter_rows(min_row=2):
                for cell in row:
                    cell.alignment = Alignment(wrap_text=True, vertical="top")

    print(f"Created: {REPORTS / 'DataGuard_QA_Quality_Report.xlsx'}")
    print(f"Source records: {row_count}")
    print(f"Quality checks: {passed} passed, {failed} failed")


if __name__ == "__main__":
    main()