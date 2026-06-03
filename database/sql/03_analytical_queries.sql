-- Projet Bloc 1 : Olist Data Platform
-- Requêtes analytiques PostgreSQL


-- 1. Nombre total de commandes
SELECT
    COUNT(*) AS total_orders
FROM orders;

-- 2. Répartition des commandes par statut
SELECT
    order_status,
    COUNT(*) AS total_orders
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC;

-- 3. Chiffre d'affaires total
SELECT
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM order_payments;

-- 4. Chiffre d'affaires par type de paiement
SELECT
    payment_type,
    ROUND(SUM(payment_value), 2) AS revenue,
    COUNT(*) AS payment_count
FROM order_payments
GROUP BY payment_type
ORDER BY revenue DESC;

-- 5. Chiffre d'affaires par État client
SELECT
    c.customer_state,
    ROUND(SUM(p.payment_value), 2) AS revenue
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_payments p
    ON o.order_id = p.order_id
GROUP BY c.customer_state
ORDER BY revenue DESC;

-- 6. Nombre de commandes par mois
SELECT
    DATE_TRUNC('month', order_purchase_timestamp) AS order_month,
    COUNT(*) AS total_orders
FROM orders
GROUP BY order_month
ORDER BY order_month;

-- 7. Top 10 des catégories de produits par chiffre d'affaires
SELECT
    pr.product_category_name,
    ROUND(SUM(oi.price + oi.freight_value), 2) AS revenue,
    COUNT(*) AS total_items
FROM order_items oi
JOIN products pr
    ON oi.product_id = pr.product_id
GROUP BY pr.product_category_name
ORDER BY revenue DESC
LIMIT 10;

-- 8. Top 10 des vendeurs par chiffre d'affaires
SELECT
    s.seller_id,
    s.seller_city,
    s.seller_state,
    ROUND(SUM(oi.price + oi.freight_value), 2) AS revenue,
    COUNT(*) AS total_items
FROM sellers s
JOIN order_items oi
    ON s.seller_id = oi.seller_id
GROUP BY s.seller_id, s.seller_city, s.seller_state
ORDER BY revenue DESC
LIMIT 10;

-- 9. Panier moyen par État client
SELECT
    c.customer_state,
    ROUND(AVG(p.payment_value), 2) AS average_payment
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_payments p
    ON o.order_id = p.order_id
GROUP BY c.customer_state
ORDER BY average_payment DESC;

-- 10. Délai moyen de livraison en jours
SELECT
    ROUND(
        AVG(
            EXTRACT(
                DAY FROM order_delivered_customer_date - order_purchase_timestamp
            )
        ),
        2
    ) AS average_delivery_days
FROM orders
WHERE order_delivered_customer_date IS NOT NULL
  AND order_purchase_timestamp IS NOT NULL;