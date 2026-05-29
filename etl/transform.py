import pandas as pd
from extract import extract_table


def clean_orders():
    orders = extract_table("orders")

    # Conversion dates
    orders["order_purchase_timestamp"] = pd.to_datetime(
        orders["order_purchase_timestamp"]
    )

    # Supprimer valeurs nulles
    orders = orders.dropna()

    return orders


def clean_customers():
    customers = extract_table("customers")

    # Supprimer doublons
    customers = customers.drop_duplicates()

    return customers


if __name__ == "__main__":
    orders = clean_orders()
    customers = clean_customers()

    print("Orders cleaned:")
    print(orders.head())

    print("Customers cleaned:")
    print(customers.head())