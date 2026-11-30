
"""Data quality validation for the Amazon India sales dataset."""

import pandas as pd


def validate_amazon_sales(df: pd.DataFrame) -> None:
    """Validate the structure and basic quality of Amazon India sales data."""

    required_columns = [
        "Order ID",
        "Date",
        "Status",
        "Fulfilment",
        "Sales Channel",
        "ship-service-level",
        "Category",
        "Qty",
        "currency",
        "Amount",
        "ship-city",
        "ship-state",
        "ship-country",
    ]

    # 1. Check whether all required columns exist.
    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # 2. Order ID must not be empty.
    if df["Order ID"].isna().any():
        raise ValueError("Some records have a missing Order ID.")

    if df["Order ID"].astype(str).str.strip().eq("").any():
        raise ValueError("Some records have a blank Order ID.")

    # 3. Validate dates. Dataset format: MM-DD-YY.
    dates = pd.to_datetime(
    df["Date"],
    format="mixed",
    dayfirst=False,
    errors="coerce"
    )

    invalid_dates = df["Date"].notna() & dates.isna()

    if invalid_dates.any():
        raise ValueError(
            f"Found {invalid_dates.sum()} invalid date values."
        )

    if dates.isna().any():
        raise ValueError("Some records have missing dates.")

    # 4. Quantity must be numeric and non-negative.
    quantity = pd.to_numeric(df["Qty"], errors="coerce")

    if quantity.isna().any():
        raise ValueError("Quantity contains missing or non-numeric values.")

    if (quantity < 0).any():
        raise ValueError("Quantity cannot be negative.")

    if (quantity % 1 != 0).any():
        raise ValueError("Quantity must contain whole numbers.")

    # 5. Amount may be missing in the source data,
    # but every available amount must be numeric and non-negative.
    # Amount may be missing, but supplied values must be numeric.
    amount_text = df["Amount"].astype("string").str.strip()
    supplied_amount = amount_text.notna() & amount_text.ne("")
    amount = pd.to_numeric(
    amount_text.where(supplied_amount),
    errors="coerce"
    )

    invalid_amounts = supplied_amount & amount.isna()

    if invalid_amounts.any():
        raise ValueError("Amount contains non-numeric values.")

    if (amount.dropna() < 0).any():
        raise ValueError("Amount cannot be negative.")

    # 6. Check currency.
    currencies = df["currency"].dropna().astype(str).str.strip()

    if currencies.empty or not currencies.eq("INR").all():
        raise ValueError("Missing or unexpected currency found. Expected INR.")

    # 7. Check country values where provided.
    countries = (
        df["ship-country"]
        .dropna()
        .astype(str)
        .str.strip()
        .str.upper()
    )

    if not countries.eq("IN").all():
        raise ValueError("Unexpected country found. Expected IN.")

    # 8. Check important text fields.
    for column in ["Status", "Category", "Fulfilment"]:
        if df[column].dropna().astype(str).str.strip().eq("").any():
            raise ValueError(f"{column} contains blank text values.")

    # Missing Amount and shipping details are reported separately.
    # They are not automatically rejected because they exist in the source.

    print("Amazon India data validation passed.")
    print(f"Total records: {len(df):,}")
    print(f"Missing Amount values: {df['Amount'].isna().sum():,}")
    print(f"Exact duplicate rows: {df.duplicated().sum():,}")
