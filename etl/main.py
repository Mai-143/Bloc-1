from load import save_processed_data


def run_etl():
    print("Starting ETL pipeline...")

    save_processed_data()

    print("ETL pipeline completed successfully.")


if __name__ == "__main__":
    run_etl()