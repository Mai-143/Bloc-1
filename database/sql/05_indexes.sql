-- Projet Bloc 1 : Olist Data Platform
-- Index pour optimiser les requêtes


CREATE INDEX IF NOT EXISTS idx_orders_customer_id
ON orders(customer_id);

CREATE INDEX IF NOT EXISTS idx_orders_purchase_timestamp
ON orders(order_purchase_timestamp);

CREATE INDEX IF NOT EXISTS idx_order_items_product_id
ON order_items(product_id);

CREATE INDEX IF NOT EXISTS idx_order_items_seller_id
ON order_items(seller_id);

CREATE INDEX IF NOT EXISTS idx_order_payments_order_id
ON order_payments(order_id);

CREATE INDEX IF NOT EXISTS idx_customers_state
ON customers(customer_state);

CREATE INDEX IF NOT EXISTS idx_sellers_state
ON sellers(seller_state);

CREATE INDEX IF NOT EXISTS idx_geolocation_zip
ON geolocation(geolocation_zip_code_prefix);