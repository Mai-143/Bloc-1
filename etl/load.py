from transform import clean_orders, clean_customers


def save_processed_data():
    orders = clean_orders()
    customers = clean_customers()

    orders.to_csv(
        "data/processed/orders_cleaned.csv",
        index=False
    )

    customers.to_csv(
        "data/processed/customers_cleaned.csv",
        index=False
    )

    print("Processed files saved in data/processed")


if __name__ == "__main__":
    save_processed_data()