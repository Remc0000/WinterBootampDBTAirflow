MERGE INTO seed.customers AS target
USING (SELECT * FROM VALUES
    (1, 'Alpine Ski House', 'Consumer', 'United States'),
    (2, 'Contoso Retail', 'Corporate', 'United States'),
    (3, 'Fabrikam', 'Small Business', 'Canada'),
    (4, 'Adventure Works', 'Enterprise', 'United Kingdom'),
    (5, 'Northwind Traders', 'Corporate', 'Germany')
 AS sample(customer_id, customer_name, segment, country)) AS source
ON target.customer_id = source.customer_id
WHEN NOT MATCHED THEN INSERT (
    customer_id, customer_name, segment, country
) VALUES (
    source.customer_id, source.customer_name, source.segment, source.country
);

MERGE INTO seed.products AS target
USING (SELECT * FROM VALUES
    (101, 'Trail Helmet', 'Safety', CAST(59 AS DECIMAL(10,2))),
    (102, 'All-Terrain Bike', 'Bikes', CAST(1200 AS DECIMAL(10,2))),
    (103, 'Hydration Pack', 'Accessories', CAST(45 AS DECIMAL(10,2))),
    (104, 'Touring Tire', 'Components', CAST(38 AS DECIMAL(10,2))),
    (105, 'Cycling Jersey', 'Apparel', CAST(72 AS DECIMAL(10,2)))
 AS sample(product_id, product_name, category, unit_price)) AS source
ON target.product_id = source.product_id
WHEN NOT MATCHED THEN INSERT (
    product_id, product_name, category, unit_price
) VALUES (
    source.product_id, source.product_name, source.category, source.unit_price
);

MERGE INTO seed.orders AS target
USING (SELECT * FROM VALUES
    (1001, DATE '2026-08-01', 1, 101, 2),
    (1002, DATE '2026-08-02', 2, 102, 1),
    (1003, DATE '2026-08-02', 1, 103, 3),
    (1004, DATE '2026-08-03', 3, 104, 8),
    (1005, DATE '2026-08-04', 4, 102, 2),
    (1006, DATE '2026-08-05', 5, 105, 5),
    (1007, DATE '2026-08-06', 2, 101, 4),
    (1008, DATE '2026-08-07', 3, 103, 2),
    (1009, DATE '2026-08-08', 4, 104, 10),
    (1010, DATE '2026-08-09', 5, 102, 1)
 AS sample(order_id, order_date, customer_id, product_id, quantity)) AS source
ON target.order_id = source.order_id
WHEN NOT MATCHED THEN INSERT (
    order_id, order_date, customer_id, product_id, quantity
) VALUES (
    source.order_id, source.order_date, source.customer_id,
    source.product_id, source.quantity
);
