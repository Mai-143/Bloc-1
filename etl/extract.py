from pathlib import Path
import os

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine


# Chargement des variables d'environnement
PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")


ALLOWED_TABLES = {
    "customers",
    "orders",
    "order_items",
    "order_payments",
    "products",
    "sellers",
    "geolocation"
}


def get_database_url() -> str:
    """
    Construit l'URL de connexion PostgreSQL à partir des variables d'environnement.
    """
    host = os.getenv("POSTGRES_HOST", "localhost")
    port = os.getenv("POSTGRES_PORT", "5432")
    db = os.getenv("POSTGRES_DB", "ecommerce_analytics")
    user = os.getenv("POSTGRES_USER", "postgres")
    password = os.getenv("POSTGRES_PASSWORD", "")

    if password:
        return f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}"

    return f"postgresql+psycopg2://{host}:{port}/{db}"


def get_engine():
    """
    Crée le moteur de connexion PostgreSQL.
    """
    database_url = get_database_url()
    return create_engine(database_url)


def extract_table(table_name: str) -> pd.DataFrame:
    """
    Extrait une table PostgreSQL sous forme de DataFrame.
    """
    if table_name not in ALLOWED_TABLES:
        raise ValueError(
            f"Table non autorisée : {table_name}. "
            f"Tables disponibles : {sorted(ALLOWED_TABLES)}"
        )

    engine = get_engine()
    query = f"SELECT * FROM {table_name}"

    return pd.read_sql(query, engine)


def extract_all_tables() -> dict:
    """
    Extrait toutes les tables principales du projet.
    """
    data = {}

    for table_name in sorted(ALLOWED_TABLES):
        try:
            data[table_name] = extract_table(table_name)
            print(f"Table extraite : {table_name} — {data[table_name].shape[0]} lignes")
        except Exception as error:
            print(f"Erreur lors de l'extraction de la table {table_name} : {error}")

    return data


if __name__ == "__main__":
    tables = extract_all_tables()

    print("\nTables extraites :")
    for table_name, df in tables.items():
        print(f"- {table_name}: {df.shape}")

#python etl/extract.py
