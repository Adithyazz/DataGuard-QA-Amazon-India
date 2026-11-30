"""Optional lightweight Great Expectations adapter for the Amazon CSV."""
from pathlib import Path
import pandas as pd

def load_amazon_batch():
    path = Path("data/raw/Amazon Sale Report.csv")
    if not path.exists():
        raise FileNotFoundError(path)
    return pd.read_csv(path, dtype="string")

def main():
    try:
        import great_expectations as gx
    except ImportError:
        raise SystemExit("Optional dependency missing. Install great-expectations to use this adapter.")
    df = load_amazon_batch()
    # Keep this adapter informational: core validation is implemented in
    # src.data_validation and does not depend on Great Expectations APIs.
    print(f"Loaded {len(df):,} Amazon sales rows for optional expectation authoring.")
    print("Use src.data_validation.validate_amazon_sales for the project's executable rules.")

if __name__ == "__main__":
    main()
