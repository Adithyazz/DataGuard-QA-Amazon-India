
-- =====================================================
-- DATAGUARD QA - AMAZON INDIA SALES
-- Build the Amazon sales data warehouse
-- MySQL 8
-- =====================================================

USE dataguard;

-- 1. Clear previous fact records before rebuilding.
DELETE FROM fact_amazon_sales;

-- 2. Populate the date dimension.
INSERT IGNORE INTO dim_date (
    date_key,
    full_date,
    year_num,
    quarter_num,
    month_num,
    month_name,
    day_num,
    weekday_name,
    is_weekend
)
SELECT DISTINCT
    CAST(DATE_FORMAT(parsed.order_date, '%Y%m%d') AS UNSIGNED),
    parsed.order_date,
    YEAR(parsed.order_date),
    QUARTER(parsed.order_date),
    MONTH(parsed.order_date),
    MONTHNAME(parsed.order_date),
    DAY(parsed.order_date),
    DAYNAME(parsed.order_date),
    CASE WHEN DAYOFWEEK(parsed.order_date) IN (1, 7)
         THEN TRUE ELSE FALSE END
FROM (
    SELECT CASE
        WHEN CHAR_LENGTH(TRIM(order_date)) = 8
            THEN STR_TO_DATE(TRIM(order_date), '%m-%d-%y')
        WHEN CHAR_LENGTH(TRIM(order_date)) = 10
            THEN STR_TO_DATE(TRIM(order_date), '%m-%d-%Y')
        ELSE NULL
    END AS order_date
    FROM stg_amazon_sales_clean
) AS parsed
WHERE parsed.order_date IS NOT NULL;

-- 3. Populate the product dimension.
INSERT IGNORE INTO dim_product (category, size)
SELECT DISTINCT
    COALESCE(NULLIF(TRIM(category), ''), 'UNKNOWN'),
    COALESCE(NULLIF(TRIM(size), ''), 'UNKNOWN')
FROM stg_amazon_sales_clean;

-- 4. Populate the shipping location dimension.
INSERT IGNORE INTO dim_location (
    ship_city,
    ship_state,
    ship_postal_code,
    ship_country
)
SELECT DISTINCT
    COALESCE(NULLIF(TRIM(ship_city), ''), 'UNKNOWN'),
    COALESCE(NULLIF(TRIM(ship_state), ''), 'UNKNOWN'),
    COALESCE(NULLIF(TRIM(ship_postal_code), ''), 'UNKNOWN'),
    COALESCE(NULLIF(TRIM(ship_country), ''), 'UNKNOWN')
FROM stg_amazon_sales_clean;

-- 5. Populate the Amazon sales fact table.
INSERT INTO fact_amazon_sales (
    source_index,
    order_id,
    date_key,
    product_key,
    location_key,
    order_status,
    fulfilment,
    sales_channel,
    ship_service_level,
    courier_status,
    qty,
    currency,
    amount,
    b2b,
    fulfilled_by
)
SELECT
    s.source_index,
    TRIM(s.order_id),
    CAST(DATE_FORMAT(d.full_date, '%Y%m%d') AS UNSIGNED),
    p.product_key,
    l.location_key,
    s.order_status,
    s.fulfilment,
    s.sales_channel,
    s.ship_service_level,
    s.courier_status,
    s.qty,
    s.currency,
    s.amount,
    s.b2b,
    s.fulfilled_by
FROM stg_amazon_sales_clean s
JOIN dim_date d
    ON d.full_date = CASE
        WHEN CHAR_LENGTH(TRIM(s.order_date)) = 8
            THEN STR_TO_DATE(TRIM(s.order_date), '%m-%d-%y')
        WHEN CHAR_LENGTH(TRIM(s.order_date)) = 10
            THEN STR_TO_DATE(TRIM(s.order_date), '%m-%d-%Y')
        ELSE NULL
    END
JOIN dim_product p
    ON p.category =
       COALESCE(NULLIF(TRIM(s.category), ''), 'UNKNOWN')
   AND p.size =
       COALESCE(NULLIF(TRIM(s.size), ''), 'UNKNOWN')
JOIN dim_location l
    ON l.ship_city =
       COALESCE(NULLIF(TRIM(s.ship_city), ''), 'UNKNOWN')
   AND l.ship_state =
       COALESCE(NULLIF(TRIM(s.ship_state), ''), 'UNKNOWN')
   AND l.ship_postal_code =
       COALESCE(NULLIF(TRIM(s.ship_postal_code), ''), 'UNKNOWN')
   AND l.ship_country =
       COALESCE(NULLIF(TRIM(s.ship_country), ''), 'UNKNOWN')
WHERE s.order_id IS NOT NULL
  AND TRIM(s.order_id) <> ''
  AND s.source_index IS NOT NULL;

-- 6. Verify warehouse record counts.
SELECT 'Staging records' AS table_name, COUNT(*) AS total
FROM stg_amazon_sales_clean
UNION ALL
SELECT 'Date records', COUNT(*) FROM dim_date
UNION ALL
SELECT 'Product records', COUNT(*) FROM dim_product
UNION ALL
SELECT 'Location records', COUNT(*) FROM dim_location
UNION ALL
SELECT 'Amazon sales records', COUNT(*) FROM fact_amazon_sales;
