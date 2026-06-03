-- Projet Bloc 1 : Olist Data Platform
-- Création de vues analytiques


DROP VIEW IF EXISTS v_orders_enriched;
DROP VIEW IF EXISTS v_revenue_by_state;
DROP VIEW IF EXISTS v_monthly_revenue;

-- Vue enrichie des commandes avec clients et paiements
CREATE VIEW v_orders_enriched AS
SELECT
    o.order_id,
    o.customer_id,
    c.customer_unique_id,
    c.customer_city,
    c.customer_state,
    o.order_status,
    o.order_purchase_timestamp,
    p.payment_type,
    p.payment_value
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id
LEFT JOIN order_payments p
    ON o.order_id = p.order_id;

-- Vue chiffre d'affaires par État
CREATE VIEW v_revenue_by_state AS
SELECT
    c.customer_state,
    ROUND(SUM(p.payment_value), 2) AS total_revenue,
    COUNT(DISTINCT o.order_id) AS total_orders
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_payments p
    ON o.order_id = p.order_id
GROUP BY c.customer_state;

-- Vue chiffre d'affaires mensuel
CREATE VIEW v_monthly_revenue AS
SELECT
    DATE_TRUNC('month', o.order_purchase_timestamp) AS order_month,
    ROUND(SUM(p.payment_value), 2) AS total_revenue,
    COUNT(DISTINCT o.order_id) AS total_orders
FROM orders o
JOIN order_payments p
    ON o.order_id = p.order_id
GROUP BY DATE_TRUNC('month', o.order_purchase_timestamp)
ORDER BY order_month;