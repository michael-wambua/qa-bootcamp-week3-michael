-- Rule 1: Every order belongs to a customer that exists.
SELECT o.id, o.customer_id
FROM orders o
LEFT JOIN customers c ON c.id = o.customer_id
WHERE c.id IS NULL;

-- Rule 2: No two customers share an email address.
SELECT email, COUNT(*) AS n
FROM customers
GROUP BY email
HAVING COUNT(*) > 1;

-- Rule 3: Every order item has a quantity of at least 1.
SELECT * FROM order_items WHERE quantity < 1;

-- Rule 4: No product has negative stock.
SELECT * FROM products WHERE stock < 0;

-- Rule 5: Every order has at least one item.
SELECT o.id
FROM orders o
LEFT JOIN order_items oi ON oi.order_id = o.id
WHERE oi.id IS NULL;

-- Stretch: order total equals the sum of quantity x unit_price across its items.
SELECT o.id, o.total, ROUND(SUM(oi.quantity * oi.unit_price), 2) AS items_sum
FROM orders o
JOIN order_items oi ON oi.order_id = o.id
GROUP BY o.id
HAVING ABS(o.total - items_sum) > 0.01;
