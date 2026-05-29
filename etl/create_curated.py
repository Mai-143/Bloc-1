import pandas as pd
from extract import extract_table


def create_curated_dataset():

    orders = extract_table("orders")
    customers = extract_table("customers")
    order_items = extract_table("order_items")
    payments = extract_table("order_payments")

    # Merge orders + customers
    df = orders.merge(
        customers,
        on="customer_id",
        how="left"
    )

    # Merge order items
    df = df.merge(
        order_items,
        on="order_id",
        how="left"
    )

    # Merge payments
    df = df.merge(
        payments,
        on="order_id",
        how="left"
    )

    # Convert dates
    df["order_purchase_timestamp"] = pd.to_datetime(
        df["order_purchase_timestamp"]
    )

    # Create KPI columns
    df["purchase_year"] = df["order_purchase_timestamp"].dt.year
    df["purchase_month"] = df["order_purchase_timestamp"].dt.month

    # Save curated dataset
    df.to_csv(
        "data/curated/ecommerce_curated.csv",
        index=False
    )

    print("Curated dataset created successfully")


if __name__ == "__main__":
    create_curated_dataset()

#python etl/create_curated.py