"""Rule-based data quality checks for Amazon India sales data."""

from pathlib import Path
import pandas as pd


def run_quality_checks(data_dir="data/raw"):
    root = Path(data_dir)
    filename = "Amazon Sale Report.csv"
    path = root / filename

    results = []

    if not path.exists():
        return pd.DataFrame([
            {
                "entity": "amazon_sales",
                "check": "file_exists",
                "status": "FAIL",
                "detail": f"File not found: {path}"
            }
        ])

    df = pd.read_csv(path, dtype="string")

    required_columns = [
        "Order ID", "Date", "Status", "Fulfilment",
        "Sales Channel", "ship-service-level", "Category",
        "Qty", "currency", "Amount", "ship-city",
        "ship-state", "ship-country"
    ]

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    results.append({
        "entity": "amazon_sales",
        "check": "file_exists",
        "status": "PASS",
        "detail": filename
    })

    results.append({
        "entity": "amazon_sales",
        "check": "row_count",
        "status": "PASS" if len(df) > 0 else "FAIL",
        "detail": f"{len(df)} records found"
    })

    results.append({
        "entity": "amazon_sales",
        "check": "required_columns",
        "status": "PASS" if not missing_columns else "FAIL",
        "detail": (
            "All required columns are present"
            if not missing_columns
            else f"Missing columns: {missing_columns}"
        )
    })

    if missing_columns:
        return pd.DataFrame(results)

    # Completeness: check important fields.
    for col in ["Order ID", "Date", "Status", "Qty"]:
        missing = int(df[col].isna().sum())
        blank = int(df[col].fillna("").str.strip().eq("").sum())

        failures = max(missing, blank)

        results.append({
            "entity": "amazon_sales",
            "check": f"required_values_{col}",
            "status": "PASS" if failures == 0 else "FAIL",
            "detail": f"{failures} missing or blank values"
        })

    # Uniqueness: identify completely duplicated records.
    duplicate_rows = int(df.duplicated().sum())

    results.append({
        "entity": "amazon_sales",
        "check": "duplicate_rows",
        "status": "PASS" if duplicate_rows == 0 else "FAIL",
        "detail": f"{duplicate_rows} completely duplicated rows"
    })

    # Validity: validate dates.
    dates = pd.to_datetime(
        df["Date"],
        format="mixed",
        dayfirst=False,
        errors="coerce"
    )

    invalid_dates = int(
        (df["Date"].notna() & dates.isna()).sum()
    )

    results.append({
        "entity": "amazon_sales",
        "check": "valid_dates",
        "status": "PASS" if invalid_dates == 0 else "FAIL",
        "detail": f"{invalid_dates} invalid date values"
    })

    latest = dates.max()

    results.append({
        "entity": "amazon_sales",
        "check": "latest_timestamp",
        "status": "PASS" if pd.notna(latest) else "FAIL",
        "detail": str(latest) if pd.notna(latest) else "No valid dates"
    })

    # Validity: quantity must be numeric, non-negative and whole.
    qty = pd.to_numeric(df["Qty"], errors="coerce")
    invalid_qty = int(
        (qty.isna() | (qty < 0) | (qty % 1 != 0)).sum()
    )

    results.append({
        "entity": "amazon_sales",
        "check": "valid_quantity",
        "status": "PASS" if invalid_qty == 0 else "FAIL",
        "detail": f"{invalid_qty} invalid quantity values"
    })

    # Amount can be missing in the source, but supplied values
    # must be numeric and non-negative.
    amount = pd.to_numeric(df["Amount"], errors="coerce")
    supplied_amount = df["Amount"].notna() & (
        df["Amount"].str.strip() != ""
    )

    invalid_amount = int(
        (supplied_amount & (amount.isna() | (amount < 0))).sum()
    )

    results.append({
        "entity": "amazon_sales",
        "check": "valid_amount",
        "status": "PASS" if invalid_amount == 0 else "FAIL",
        "detail": f"{invalid_amount} invalid amount values"
    })
    missing_amount = int(amount.isna().sum())

    results.append({
        "entity": "amazon_sales",
        "check": "missing_amount",
        "status": "INFO" if missing_amount > 0 else "PASS",
        "detail": f"{missing_amount} missing Amount values"
    })

    # Consistency: this project expects Indian sales data.
    currencies = df["currency"].dropna().str.strip().str.upper()
    invalid_currency = int((currencies != "INR").sum())

    results.append({
        "entity": "amazon_sales",
        "check": "valid_currency",
        "status": "PASS" if invalid_currency == 0 else "FAIL",
        "detail": f"{invalid_currency} unexpected currency values"
    })

    countries = (
        df["ship-country"].dropna().str.strip().str.upper()
    )
    invalid_country = int((countries != "IN").sum())

    results.append({
        "entity": "amazon_sales",
        "check": "valid_country",
        "status": "PASS" if invalid_country == 0 else "FAIL",
        "detail": f"{invalid_country} unexpected country values"
    })

    return pd.DataFrame(results)


def main():
    results = run_quality_checks()

    Path("reports").mkdir(exist_ok=True)
    results.to_csv("reports/quality_results.csv", index=False)

    print(results.to_string(index=False))
    print("\nQuality checks completed.")
    print("Report saved to reports/quality_results.csv")


if __name__ == "__main__":
    main()