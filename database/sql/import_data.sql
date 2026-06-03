-- Projet Bloc 1 : Olist Data Platform
-- Import des fichiers CSV bruts dans PostgreSQL


-- Exécusion de ce script
-- psql -U postgres -d ecommerce_analytics -f database/sql/import_data.sql

\copy customers FROM 'data/raw/olist_customers_dataset.csv' DELIMITER ',' CSV HEADER;

\copy orders FROM 'data/raw/olist_orders_dataset.csv' DELIMITER ',' CSV HEADER;

\copy products FROM 'data/raw/olist_products_dataset.csv' DELIMITER ',' CSV HEADER;

\copy sellers FROM 'data/raw/olist_sellers_dataset.csv' DELIMITER ',' CSV HEADER;

\copy order_items FROM 'data/raw/olist_order_items_dataset.csv' DELIMITER ',' CSV HEADER;

\copy order_payments FROM 'data/raw/olist_order_payments_dataset.csv' DELIMITER ',' CSV HEADER;

\copy geolocation FROM 'data/raw/olist_geolocation_dataset.csv' DELIMITER ',' CSV HEADER;


-- Fin de l'import
