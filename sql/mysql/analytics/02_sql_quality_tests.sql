-- Amazon India sales SQL quality checks. Defect queries should return zero.
USE dataguard;

SELECT 'missing_order_id' AS check_name, COUNT(*) AS failures
FROM stg_amazon_sales WHERE order_id IS NULL OR TRIM(order_id)=''
UNION ALL
SELECT 'missing_order_date', COUNT(*)
FROM stg_amazon_sales WHERE order_date IS NULL OR TRIM(order_date)=''
UNION ALL
SELECT 'negative_quantity', COUNT(*)
FROM stg_amazon_sales WHERE qty < 0
UNION ALL
SELECT 'negative_amount', COUNT(*)
FROM stg_amazon_sales WHERE amount < 0
UNION ALL
SELECT 'unexpected_currency', COUNT(*)
FROM stg_amazon_sales WHERE currency IS NOT NULL AND UPPER(TRIM(currency)) <> 'INR'
UNION ALL
SELECT 'unexpected_country', COUNT(*)
FROM stg_amazon_sales WHERE ship_country IS NOT NULL AND UPPER(TRIM(ship_country)) <> 'IN';

-- Row counts across staging and warehouse.
SELECT 'stg_amazon_sales' AS table_name, COUNT(*) AS row_count FROM stg_amazon_sales
UNION ALL SELECT 'dim_date', COUNT(*) FROM dim_date
UNION ALL SELECT 'dim_product', COUNT(*) FROM dim_product
UNION ALL SELECT 'dim_location', COUNT(*) FROM dim_location
UNION ALL SELECT 'fact_amazon_sales', COUNT(*) FROM fact_amazon_sales;

-- Revenue reconciliation: expected difference is 0.00 when all source rows
-- are represented in the fact table. Investigate excluded records if not.
SELECT
  (SELECT ROUND(SUM(amount),2) FROM stg_amazon_sales) AS source_revenue_inr,
  (SELECT ROUND(SUM(amount),2) FROM fact_amazon_sales) AS warehouse_revenue_inr;
