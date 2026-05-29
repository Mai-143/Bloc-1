\copy customers FROM 'data/raw/olist_customers_dataset.csv' DELIMITER ',' CSV HEADER;

\copy orders FROM 'data/raw/olist_orders_dataset.csv' DELIMITER ',' CSV HEADER;

\copy products FROM 'data/raw/olist_products_dataset.csv' DELIMITER ',' CSV HEADER;

\copy sellers FROM 'data/raw/olist_sellers_dataset.csv' DELIMITER ',' CSV HEADER;

\copy order_items FROM 'data/raw/olist_order_items_dataset.csv' DELIMITER ',' CSV HEADER;

\copy order_payments FROM 'data/raw/olist_order_payments_dataset.csv' DELIMITER ',' CSV HEADER;
