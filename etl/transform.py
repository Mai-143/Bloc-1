import pandas as pd

from extract import extract_table


def clean_customers() -> pd.DataFrame:
    """Nettoie la table customers."""
    customers = extract_table("customers")

    customers = customers.drop_duplicates()
    customers["customer_city"] = customers["customer_city"].str.lower().str.strip()
    customers["customer_state"] = customers["customer_state"].str.upper().str.strip()

    return customers


def clean_orders() -> pd.DataFrame:
    """Nettoie la table orders."""
    orders = extract_table("orders")

    date_columns = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    for column in date_columns:
        orders[column] = pd.to_datetime(orders[column], errors="coerce")

    orders = orders.drop_duplicates(subset=["order_id"])
    orders = orders.dropna(subset=["order_id", "customer_id", "order_purchase_timestamp"])

    return orders


def clean_products() -> pd.DataFrame:
    """Nettoie la table products."""
    products = extract_table("products")

    products = products.drop_duplicates(subset=["product_id"])
    products["product_category_name"] = (
        products["product_category_name"]
        .fillna("unknown")
        .str.lower()
        .str.strip()
    )

    numeric_columns = [
        "product_name_lenght",
        "product_description_lenght",
        "product_photos_qty",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm"
    ]

    for column in numeric_columns:
        products[column] = pd.to_numeric(products[column], errors="coerce")

    return products


def clean_sellers() -> pd.DataFrame:
    """Nettoie la table sellers."""
    sellers = extract_table("sellers")

    sellers = sellers.drop_duplicates(subset=["seller_id"])
    sellers["seller_city"] = sellers["seller_city"].str.lower().str.strip()
    sellers["seller_state"] = sellers["seller_state"].str.upper().str.strip()

    return sellers


def clean_order_items() -> pd.DataFrame:
    """Nettoie la table order_items."""
    order_items = extract_table("order_items")

    order_items["shipping_limit_date"] = pd.to_datetime(
        order_items["shipping_limit_date"],
        errors="coerce"
    )

    order_items["price"] = pd.to_numeric(order_items["price"], errors="coerce")
    order_items["freight_value"] = pd.to_numeric(order_items["freight_value"], errors="coerce")

    order_items = order_items.drop_duplicates(subset=["order_id", "order_item_id"])
    order_items = order_items.dropna(subset=["order_id", "order_item_id", "product_id", "seller_id"])

    return order_items


def clean_order_payments() -> pd.DataFrame:
    """Nettoie la table order_payments."""
    payments = extract_table("order_payments")

    payments["payment_installments"] = pd.to_numeric(
        payments["payment_installments"],
        errors="coerce"
    )

    payments["payment_value"] = pd.to_numeric(
        payments["payment_value"],
        errors="coerce"
    )

    payments = payments.drop_duplicates(subset=["order_id", "payment_sequential"])
    payments = payments.dropna(subset=["order_id", "payment_sequential"])

    return payments


def clean_geolocation() -> pd.DataFrame:
    """Nettoie la table geolocation."""
    geolocation = extract_table("geolocation")

    geolocation = geolocation.drop_duplicates()
    geolocation["geolocation_city"] = geolocation["geolocation_city"].str.lower().str.strip()
    geolocation["geolocation_state"] = geolocation["geolocation_state"].str.upper().str.strip()

    geolocation["geolocation_lat"] = pd.to_numeric(
        geolocation["geolocation_lat"],
        errors="coerce"
    )

    geolocation["geolocation_lng"] = pd.to_numeric(
        geolocation["geolocation_lng"],
        errors="coerce"
    )

    return geolocation


def clean_all_tables() -> dict:
    """Nettoie toutes les tables principales."""
    cleaned_tables = {
        "customers": clean_customers(),
        "orders": clean_orders(),
        "products": clean_products(),
        "sellers": clean_sellers(),
        "order_items": clean_order_items(),
        "order_payments": clean_order_payments(),
        "geolocation": clean_geolocation()
    }

    return cleaned_tables


if __name__ == "__main__":
    tables = clean_all_tables()

    print("Tables nettoyées :")
    for table_name, df in tables.items():
        print(f"- {table_name}: {df.shape}")