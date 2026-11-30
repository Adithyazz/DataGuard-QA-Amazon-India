
"""Load and validate Amazon India sales CSV into MySQL staging."""

from pathlib import Path

import pandas as pd
from sqlalchemy import text

from src.mysql_db import get_engine
from src.data_validation import validate_amazon_sales

ROOT = Path(__file__).resolve().parent.parent
RAW_FOLDER = ROOT / "data" / "raw"
CSV_FILE = "Amazon Sale Report.csv"

COLUMN_MAPPING = {
    "index": "source_index",
    "Order ID": "order_id",
    "Date": "order_date",
    "Status": "order_status",
    "Fulfilment": "fulfilment",
    "Sales Channel": "sales_channel",
    "ship-service-level": "ship_service_level",
    "Category": "category",
    "Size": "size",
    "Courier Status": "courier_status",
    "Qty": "qty",
    "currency": "currency",
    "Amount": "amount",
    "ship-city": "ship_city",
    "ship-state": "ship_state",
    "ship-postal-code": "ship_postal_code",
    "ship-country": "ship_country",
    "B2B": "b2b",
    "fulfilled-by": "fulfilled_by",
    "New": "new_value",
    "PendingS": "pending_s",
}


def main():
    file_path = RAW_FOLDER / CSV_FILE

    if not file_path.exists():
        raise FileNotFoundError(f"CSV file not found: {file_path}")

    print(f"Reading {CSV_FILE}...")

    # Preserve the original source columns for validation.
    data = pd.read_csv(file_path, dtype=str)
    print(f"Found {len(data)} rows.")

    print("Validating source data...")
    validate_amazon_sales(data)
    print("Source validation passed.")

    # Rename source columns to match MySQL staging table.
    data = data.rename(columns=COLUMN_MAPPING)

    # Convert numeric fields to appropriate types.
    data["source_index"] = pd.to_numeric(
        data["source_index"], errors="raise"
    ).astype("int64")

    data["qty"] = pd.to_numeric(data["qty"], errors="coerce").astype("Int64")

    for column in ["amount", "new_value", "pending_s"]:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    # Convert B2B text values to Boolean.
    data["b2b"] = (
        data["b2b"].str.strip().str.lower()
        .map({"true": True, "false": False})
    )

    engine = get_engine()

    try:
        print("Loading records into MySQL...")

        with engine.begin() as connection:
            print("Creating separate clean Amazon staging table...")

            data.to_sql(
                name="stg_amazon_sales_clean",
                con=connection,
                if_exists="replace",
                index=False,
                chunksize=1000,
                method="multi",
            )

        print("Amazon ETL completed successfully!")
        print(f"Rows loaded: {len(data)}")

    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
