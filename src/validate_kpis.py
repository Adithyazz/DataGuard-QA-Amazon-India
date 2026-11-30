"""Reconcile Amazon India source, warehouse and Power BI view KPIs."""
from decimal import Decimal
from sqlalchemy import text
from src.mysql_db import get_engine

SOURCE_SQL = """
SELECT COUNT(DISTINCT order_id) AS total_orders,
       SUM(qty) AS units_sold,
       SUM(amount) AS total_revenue_inr
FROM stg_amazon_sales_clean
"""
FACT_SQL = """
SELECT COUNT(DISTINCT order_id) AS total_orders,
       SUM(qty) AS units_sold,
       SUM(amount) AS total_revenue_inr
FROM fact_amazon_sales
"""
VIEW_SQL = """
SELECT
    total_orders,
    total_quantity AS units_sold,
    total_revenue AS total_revenue_inr
FROM vw_revenue_summary
"""

def money(v):
    return Decimal(str(v or 0)).quantize(Decimal("0.01"))

def main():
    engine = get_engine()
    try:
        with engine.connect() as conn:
            source = conn.execute(text(SOURCE_SQL)).mappings().one()
            fact = conn.execute(text(FACT_SQL)).mappings().one()
            view = conn.execute(text(VIEW_SQL)).mappings().one()
    finally:
        engine.dispose()
    checks = []
    for key in ("total_orders", "units_sold"):
        checks.append((f"staging vs warehouse {key}", int(source[key] or 0), int(fact[key] or 0)))
        checks.append((f"warehouse vs Power BI view {key}", int(fact[key] or 0), int(view[key] or 0)))
    for key in ("total_revenue_inr",):
        checks.append((f"staging vs warehouse {key}", money(source[key]), money(fact[key])))
        checks.append((f"warehouse vs Power BI view {key}", money(fact[key]), money(view[key])))
    failed = []
    for name, left, right in checks:
        ok = left == right
        print(f"{name}: {left} vs {right} => {'PASS' if ok else 'FAIL'}")
        if not ok: failed.append(name)
    if failed:
        raise SystemExit("KPI reconciliation failed: " + ", ".join(failed))
    print("All Amazon dashboard KPI reconciliation checks passed.")

if __name__ == "__main__":
    main()
