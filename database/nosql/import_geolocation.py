from pathlib import Path
import os

import pandas as pd
from dotenv import load_dotenv
from pymongo import MongoClient


PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")

RAW_GEOLOCATION_PATH = PROJECT_ROOT / "data" / "raw" / "olist_geolocation_dataset.csv"

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
MONGO_DB = os.getenv("MONGO_DB", "ecommerce_analytics")
MONGO_COLLECTION = os.getenv("MONGO_COLLECTION", "geolocation")


def load_geolocation_data() -> pd.DataFrame:
    """Charge et prépare le fichier de géolocalisation."""
    if not RAW_GEOLOCATION_PATH.exists():
        raise FileNotFoundError(f"Fichier introuvable : {RAW_GEOLOCATION_PATH}")

    geolocation = pd.read_csv(RAW_GEOLOCATION_PATH)

    geolocation = geolocation.drop_duplicates()
    geolocation["geolocation_city"] = (
        geolocation["geolocation_city"]
        .str.lower()
        .str.strip()
    )
    geolocation["geolocation_state"] = (
        geolocation["geolocation_state"]
        .str.upper()
        .str.strip()
    )

    return geolocation


def connect_to_mongo():
    """Crée la connexion à MongoDB."""
    client = MongoClient(MONGO_URI)
    db = client[MONGO_DB]
    collection = db[MONGO_COLLECTION]

    return client, db, collection


def import_geolocation_to_mongo() -> None:
    """Importe les données de géolocalisation dans MongoDB."""
    geolocation = load_geolocation_data()

    client, db, collection = connect_to_mongo()

    # Réinitialisation de la collection pour éviter les doublons à chaque relance
    collection.delete_many({})

    documents = geolocation.to_dict(orient="records")

    if documents:
        collection.insert_many(documents)

    # Index utiles pour les recherches géographiques
    collection.create_index("geolocation_zip_code_prefix")
    collection.create_index("geolocation_state")
    collection.create_index("geolocation_city")

    print("Import MongoDB terminé.")
    print(f"Base MongoDB : {MONGO_DB}")
    print(f"Collection : {MONGO_COLLECTION}")
    print(f"Documents insérés : {collection.count_documents({})}")

    client.close()


if __name__ == "__main__":
    import_geolocation_to_mongo()