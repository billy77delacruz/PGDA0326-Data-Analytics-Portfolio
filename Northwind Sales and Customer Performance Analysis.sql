SELECT COUNT(*) AS total_customers
FROM northwind.customers;

SELECT
    (SELECT COUNT(*) FROM northwind.orders) AS total_orders,
    (SELECT COUNT(*) FROM northwind.products) AS total_products,
    (SELECT COUNT(*) FROM northwind.order_details) AS total_order_details,
    (SELECT COUNT(*) FROM northwind.suppliers) AS total_suppliers;
    
    SELECT
    TABLE_NAME,
    COLUMN_NAME,
    REFERENCED_TABLE_NAME,
    REFERENCED_COLUMN_NAME
FROM information_schema.KEY_COLUMN_USAGE
WHERE TABLE_SCHEMA = 'northwind'
AND REFERENCED_TABLE_NAME IS NOT NULL;

SELECT
    c.company AS customer,
    COUNT(o.id) AS total_orders
FROM northwind.customers AS c
LEFT JOIN northwind.orders AS o
    ON c.id = o.customer_id
GROUP BY c.id, c.company
ORDER BY total_orders DESC;

SELECT
    p.product_name,
    SUM(od.quantity) AS total_quantity_sold,
    ROUND(SUM(od.quantity * od.unit_price *
        (1 - od.discount)), 2) AS sales_revenue
FROM northwind.products AS p
INNER JOIN northwind.order_details AS od
    ON p.id = od.product_id
GROUP BY p.id, p.product_name
ORDER BY sales_revenue DESC;

SELECT
    c.company AS customer,
    COUNT(DISTINCT o.id) AS total_orders,
    ROUND(SUM(od.quantity * od.unit_price *
        (1 - od.discount)), 2) AS sales_revenue
FROM northwind.customers AS c
INNER JOIN northwind.orders AS o
    ON c.id = o.customer_id
INNER JOIN northwind.order_details AS od
    ON o.id = od.order_id
GROUP BY c.id, c.company
ORDER BY sales_revenue DESC;

SELECT
    DATE_FORMAT(o.order_date, '%Y-%m') AS sales_month,
    COUNT(DISTINCT o.id) AS total_orders,
    ROUND(SUM(od.quantity * od.unit_price *
        (1 - od.discount)), 2) AS sales_revenue
FROM northwind.orders AS o
INNER JOIN northwind.order_details AS od
    ON o.id = od.order_id
GROUP BY sales_month
ORDER BY sales_month;

SELECT
    COUNT(DISTINCT order_id) AS orders_with_details,
    SUM(quantity) AS total_quantity,
    ROUND(SUM(quantity * unit_price *
        (1 - discount)), 2) AS total_revenue
FROM northwind.order_details;

SELECT
    o.id AS order_id,
    o.order_date,
    o.customer_id
FROM northwind.orders AS o
LEFT JOIN northwind.order_details AS od
    ON o.id = od.order_id
WHERE od.order_id IS NULL;