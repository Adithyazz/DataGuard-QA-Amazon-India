-- DataGuard QA: Amazon India Sales analytics views (MySQL 8)
USE dataguard;

CREATE OR REPLACE VIEW vw_amazon_sales_clean AS
SELECT
    f.order_id,
    d.full_date AS order_date,
    f.order_status,
    f.fulfilment,
    f.sales_channel,
    p.category,
    f.qty AS quantity,
    f.currency,
    f.amount AS amount_inr,
    l.ship_city AS city,
    l.ship_state AS state,
    l.ship_country AS country
FROM fact_amazon_sales f
LEFT JOIN dim_date d ON d.date_key = f.date_key
LEFT JOIN dim_product p ON p.product_key = f.product_key
LEFT JOIN dim_location l ON l.location_key = f.location_key;

CREATE OR REPLACE VIEW vw_revenue_summary AS
SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(qty) AS units_sold,
    SUM(amount) AS total_revenue_inr,
    AVG(amount) AS average_order_value_inr,
    SUM(CASE WHEN LOWER(order_status) LIKE '%cancel%' THEN 1 ELSE 0 END) AS cancelled_records
FROM fact_amazon_sales;

CREATE OR REPLACE VIEW vw_monthly_sales AS
SELECT
    d.year_num,
    d.month_num,
    d.month_name,
    SUM(f.amount) AS total_revenue_inr,
    COUNT(DISTINCT f.order_id) AS total_orders,
    SUM(f.qty) AS units_sold
FROM fact_amazon_sales f
JOIN dim_date d ON d.date_key = f.date_key
GROUP BY d.year_num, d.month_num, d.month_name;

CREATE OR REPLACE VIEW vw_top_categories AS
SELECT
    p.category,
    SUM(f.amount) AS total_revenue_inr,
    COUNT(DISTINCT f.order_id) AS total_orders,
    SUM(f.qty) AS units_sold
FROM fact_amazon_sales f
JOIN dim_product p ON p.product_key = f.product_key
GROUP BY p.category;

CREATE OR REPLACE VIEW vw_sales_by_state AS
SELECT
    l.ship_state AS state,
    SUM(f.amount) AS total_revenue_inr,
    COUNT(DISTINCT f.order_id) AS total_orders,
    SUM(f.qty) AS units_sold
FROM fact_amazon_sales f
JOIN dim_location l ON l.location_key = f.location_key
GROUP BY l.ship_state;
