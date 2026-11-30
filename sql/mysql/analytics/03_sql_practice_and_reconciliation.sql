-- DataGuard QA: beginner SQL practice using Amazon India Sales
USE dataguard;

-- 1. JOIN: sales rows with product and shipping dimensions.
SELECT f.order_id, f.order_status, p.category, l.ship_city, l.ship_state, f.amount
FROM fact_amazon_sales f
LEFT JOIN dim_product p ON p.product_key=f.product_key
LEFT JOIN dim_location l ON l.location_key=f.location_key
LIMIT 20;

-- 2. FILTER: delivered orders only (source status values vary).
SELECT order_id, order_status, amount, currency
FROM fact_amazon_sales
WHERE LOWER(order_status) LIKE '%delivered%'
ORDER BY amount DESC
LIMIT 20;

-- 3. AGGREGATION: sales and units by order status.
SELECT order_status, COUNT(*) AS sales_records,
       COUNT(DISTINCT order_id) AS orders, SUM(qty) AS units,
       SUM(amount) AS revenue_inr
FROM fact_amazon_sales
GROUP BY order_status
ORDER BY revenue_inr DESC;

-- 4. GROUP BY: revenue by state.
SELECT l.ship_state, COUNT(DISTINCT f.order_id) AS orders,
       SUM(f.amount) AS revenue_inr
FROM fact_amazon_sales f
JOIN dim_location l ON l.location_key=f.location_key
GROUP BY l.ship_state
ORDER BY revenue_inr DESC;

-- 5. DATA QUALITY: duplicate source records.
SELECT source_index, COUNT(*) AS copies
FROM stg_amazon_sales
GROUP BY source_index
HAVING COUNT(*) > 1;

-- 6. RECONCILIATION: source amount versus warehouse amount.
SELECT
  (SELECT ROUND(SUM(amount),2) FROM stg_amazon_sales) AS source_revenue_inr,
  (SELECT ROUND(SUM(amount),2) FROM fact_amazon_sales) AS warehouse_revenue_inr,
  (SELECT ROUND(SUM(amount),2) FROM stg_amazon_sales)
   - (SELECT ROUND(SUM(amount),2) FROM fact_amazon_sales) AS difference_inr;

-- 7. FILTER + NULL investigation: records without supplied amount.
SELECT COUNT(*) AS missing_amount_rows
FROM stg_amazon_sales
WHERE amount IS NULL;

-- 8. TIMELINESS: latest order date loaded.
SELECT MAX(full_date) AS latest_order_date FROM dim_date;
