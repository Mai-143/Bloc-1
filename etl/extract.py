import pandas as pd
from sqlalchemy import create_engine


def get_engine():
    return create_engine("postgresql+psycopg2://localhost/ecommerce_analytics")


def extract_table(table_name):
    engine = get_engine()
    query = f"SELECT * FROM {table_name}"
    return pd.read_sql(query, engine)


if __name__ == "__main__":
    customers = extract_table("customers")
    orders = extract_table("orders")

    print("Customers:")
    print(customers.head())

    print("Orders:")
    print(orders.head())

#python etl/extract.py
