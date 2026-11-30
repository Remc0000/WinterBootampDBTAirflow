CREATE SCHEMA IF NOT EXISTS seed;

CREATE TABLE IF NOT EXISTS seed.customers (
    customer_id INT NOT NULL,
    customer_name STRING NOT NULL,
    segment STRING NOT NULL,
    country STRING NOT NULL
) USING DELTA;

CREATE TABLE IF NOT EXISTS seed.products (
    product_id INT NOT NULL,
    product_name STRING NOT NULL,
    category STRING NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL
) USING DELTA;

CREATE TABLE IF NOT EXISTS seed.orders (
    order_id INT NOT NULL,
    order_date DATE NOT NULL,
    customer_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL
) USING DELTA;
