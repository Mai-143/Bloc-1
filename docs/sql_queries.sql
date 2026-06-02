SELECT COUNT(*) FROM orders;

SELECT SUM(payment_value)
FROM order_payments;

SELECT customer_state, COUNT(*)
FROM customers
GROUP BY customer_state;