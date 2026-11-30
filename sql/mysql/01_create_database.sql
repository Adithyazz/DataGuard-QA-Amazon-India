
-- =====================================================
-- DATAGUARD QA - AMAZON INDIA SALES DATA QUALITY PROJECT
-- Database and table setup
-- MySQL 8
-- =====================================================

CREATE DATABASE IF NOT EXISTS dataguard
CHARACTER SET utf8mb4
COLLATE utf8mb4_0900_ai_ci;

USE dataguard;

-- 1. Raw staging table: one row per source CSV record.
-- Text columns preserve source values for validation.

CREATE TABLE IF NOT EXISTS stg_amazon_sales (
    source_index INT,
    order_id VARCHAR(50),
    order_date VARCHAR(30),
    order_status VARCHAR(100),
    fulfilment VARCHAR(50),
    sales_channel VARCHAR(100),
    ship_service_level VARCHAR(50),
    category VARCHAR(100),
    size VARCHAR(30),
    courier_status VARCHAR(100),
    qty INT,
    currency VARCHAR(10),
    amount DECIMAL(12,2),
    ship_city VARCHAR(150),
    ship_state VARCHAR(100),
    ship_postal_code VARCHAR(20),
    ship_country VARCHAR(10),
    b2b BOOLEAN,
    fulfilled_by VARCHAR(100),
    new_value DECIMAL(12,2),
    pending_s DECIMAL(12,2)
);

-- 2. Date dimension.

CREATE TABLE IF NOT EXISTS dim_date (
    date_key INT PRIMARY KEY,
    full_date DATE NOT NULL UNIQUE,
    year_num SMALLINT,
    quarter_num TINYINT,
    month_num TINYINT,
    month_name VARCHAR(20),
    day_num TINYINT,
    weekday_name VARCHAR(20),
    is_weekend BOOLEAN
);

-- 3. Product dimension.
-- The source provides category and size, not a product ID.

CREATE TABLE IF NOT EXISTS dim_product (
    product_key BIGINT AUTO_INCREMENT PRIMARY KEY,
    category VARCHAR(100) NOT NULL,
    size VARCHAR(30) NOT NULL,
    UNIQUE KEY uq_product_category_size (category, size)
);

-- 4. Shipping location dimension.

CREATE TABLE IF NOT EXISTS dim_location (
    location_key BIGINT AUTO_INCREMENT PRIMARY KEY,
    ship_city VARCHAR(150),
    ship_state VARCHAR(100),
    ship_postal_code VARCHAR(20),
    ship_country VARCHAR(10),
    UNIQUE KEY uq_shipping_location
        (ship_city, ship_state, ship_postal_code, ship_country)
);

-- 5. Amazon sales fact table.
-- Each row represents one source sales-report record.

CREATE TABLE IF NOT EXISTS fact_amazon_sales (
    sales_key BIGINT AUTO_INCREMENT PRIMARY KEY,
    source_index INT NOT NULL UNIQUE,
    order_id VARCHAR(50) NOT NULL,
    date_key INT,
    product_key BIGINT,
    location_key BIGINT,
    order_status VARCHAR(100),
    fulfilment VARCHAR(50),
    sales_channel VARCHAR(100),
    ship_service_level VARCHAR(50),
    courier_status VARCHAR(100),
    qty INT,
    currency VARCHAR(10),
    amount DECIMAL(12,2),
    b2b BOOLEAN,
    fulfilled_by VARCHAR(100),

    CONSTRAINT fk_amazon_date
        FOREIGN KEY (date_key)
        REFERENCES dim_date(date_key),

    CONSTRAINT fk_amazon_product
        FOREIGN KEY (product_key)
        REFERENCES dim_product(product_key),

    CONSTRAINT fk_amazon_location
        FOREIGN KEY (location_key)
        REFERENCES dim_location(location_key)
);

-- Confirm the database and tables.

SHOW TABLES;
