SELECT
    (SELECT COUNT(*) FROM sakila.customer) AS total_customers,
    (SELECT COUNT(*) FROM sakila.film) AS total_films,
    (SELECT COUNT(*) FROM sakila.rental) AS total_rentals,
    (SELECT COUNT(*) FROM sakila.payment) AS total_payments,
    (SELECT COUNT(*) FROM sakila.store) AS total_stores;
    
    SELECT
    TABLE_NAME,
    COLUMN_NAME,
    REFERENCED_TABLE_NAME,
    REFERENCED_COLUMN_NAME
FROM information_schema.KEY_COLUMN_USAGE
WHERE TABLE_SCHEMA = 'sakila'
    AND REFERENCED_TABLE_NAME IS NOT NULL
ORDER BY TABLE_NAME;

SELECT
    c.name AS film_category,
    COUNT(r.rental_id) AS total_rentals
FROM sakila.category AS c
INNER JOIN sakila.film_category AS fc
    ON c.category_id = fc.category_id
INNER JOIN sakila.inventory AS i
    ON fc.film_id = i.film_id
INNER JOIN sakila.rental AS r
    ON i.inventory_id = r.inventory_id
GROUP BY c.category_id, c.name
ORDER BY total_rentals DESC;

SELECT
    c.customer_id,
    CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
    COUNT(DISTINCT p.rental_id) AS total_rentals,
    ROUND(SUM(p.amount), 2) AS total_revenue
FROM sakila.customer AS c
INNER JOIN sakila.payment AS p
    ON c.customer_id = p.customer_id
GROUP BY c.customer_id, c.first_name, c.last_name
ORDER BY total_revenue DESC
LIMIT 10;

SELECT
    s.store_id,
    COUNT(DISTINCT r.rental_id) AS total_rentals,
    ROUND(SUM(p.amount), 2) AS total_revenue
FROM sakila.store AS s
INNER JOIN sakila.inventory AS i
    ON s.store_id = i.store_id
INNER JOIN sakila.rental AS r
    ON i.inventory_id = r.inventory_id
LEFT JOIN sakila.payment AS p
    ON r.rental_id = p.rental_id
GROUP BY s.store_id
ORDER BY total_revenue DESC;

SELECT
    COUNT(*) AS total_payments,
    ROUND(SUM(amount), 2) AS total_revenue,
    ROUND(SUM(CASE WHEN rental_id IS NULL
        THEN amount ELSE 0 END), 2) AS unlinked_revenue
FROM sakila.payment;
