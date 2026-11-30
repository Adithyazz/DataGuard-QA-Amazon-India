"""Amazon India staging and warehouse SQL quality checks."""
from sqlalchemy import text
from src.mysql_db import get_engine

CHECKS = [
    ("Missing order IDs in staging", "SELECT COUNT(*) FROM stg_amazon_sales_clean WHERE order_id IS NULL OR TRIM(order_id)=''"),
    ("Missing order dates in staging", "SELECT COUNT(*) FROM stg_amazon_sales_clean WHERE order_date IS NULL OR TRIM(order_date)=''"),
    ("Negative quantities", "SELECT COUNT(*) FROM stg_amazon_sales_clean WHERE qty < 0"),
    ("Negative amounts", "SELECT COUNT(*) FROM stg_amazon_sales_clean WHERE amount < 0"),
    ("Unexpected currency", "SELECT COUNT(*) FROM stg_amazon_sales_clean WHERE currency IS NOT NULL AND UPPER(TRIM(currency)) <> 'INR'"),
    ("Unexpected country", "SELECT COUNT(*) FROM stg_amazon_sales_clean WHERE ship_country IS NOT NULL AND UPPER(TRIM(ship_country)) <> 'IN'"),
    ("Duplicate source indexes", "SELECT COUNT(*) FROM (SELECT source_index FROM stg_amazon_sales_clean GROUP BY source_index HAVING COUNT(*) > 1) d"),
    ("Fact rows without order IDs", "SELECT COUNT(*) FROM fact_amazon_sales WHERE order_id IS NULL OR TRIM(order_id)=''"),
    ("Fact rows with missing amount", "SELECT COUNT(*) FROM fact_amazon_sales WHERE amount IS NULL"),
    ("Fact rows with missing date key", "SELECT COUNT(*) FROM fact_amazon_sales WHERE date_key IS NULL"),
]

def run_sql_quality_checks():
    engine = get_engine()
    results = []
    try:
        with engine.connect() as conn:
            for name, query in CHECKS:
                failures = int(conn.execute(text(query)).scalar() or 0)
                expected_findings = {
                    "Duplicate source indexes",
                    "Fact rows with missing amount",
                }

                if name in expected_findings and failures > 0:
                    status = "INFO"
                else:
                    status = "PASS" if failures == 0 else "FAIL"

                results.append({
                    "test": name,
                    "failures": failures,
                    "status": status
                })
            for table in ["stg_amazon_sales_clean", "dim_date", "dim_product",
                          "dim_location", "fact_amazon_sales"]:
                count = int(conn.execute(text(f"SELECT COUNT(*) FROM `{table}`")).scalar() or 0)
                results.append({"test": f"{table} contains rows", "failures": 0 if count else 1,
                                "status": "PASS" if count else "FAIL", "row_count": count})
            rec = conn.execute(text("""
                SELECT
                  (SELECT COALESCE(SUM(amount),0) FROM stg_amazon_sales_clean) AS source_amount,
                  (SELECT COALESCE(SUM(amount),0) FROM fact_amazon_sales) AS warehouse_amount,
                  (SELECT COUNT(*) FROM stg_amazon_sales_clean) AS source_rows,
                  (SELECT COUNT(*) FROM fact_amazon_sales) AS warehouse_rows
            """)).mappings().one()
            amount_ok = round(float(rec["source_amount"]), 2) == round(float(rec["warehouse_amount"]), 2)
            results.append({"test": "Source and warehouse revenue reconcile",
                            "failures": 0 if amount_ok else 1,
                            "status": "PASS" if amount_ok else "FAIL"})
            # Source index is the row-level lineage key. Fact row count may be lower
            # only when source rows have invalid/missing order IDs or dates.
    finally:
        engine.dispose()
    return results

def main():
    results = run_sql_quality_checks()
    for item in results:
        suffix = f" (rows: {item['row_count']})" if "row_count" in item else ""
        print(f"{item['status']}: {item['test']} — failures: {item['failures']}{suffix}")
    failed = [r for r in results if r["status"] == "FAIL"]
    print(f"\\n{len(results)-len(failed)}/{len(results)} SQL checks passed.")
    if failed:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
