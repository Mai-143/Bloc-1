from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
CURATED_DIR = PROJECT_ROOT / "data" / "curated"
CURATED_PATH = CURATED_DIR / "ecommerce_curated.csv"


def load_processed_table(table_name: str) -> pd.DataFrame:
    """Charge une table nettoyée depuis data/processed."""
    path = PROCESSED_DIR / f"{table_name}_cleaned.csv"

    if not path.exists():
        raise FileNotFoundError(f"Fichier introuvable : {path}")

    return pd.read_csv(path)


def create_curated_dataset() -> pd.DataFrame:
    """
    Crée un dataset analytique final à partir des tables nettoyées.

    Le dataset final regroupe :
    - les commandes ;
    - les clients ;
    - les articles commandés ;
    - les produits ;
    - les vendeurs ;
    - les paiements agrégés.
    """
    customers = load_processed_table("customers")
    orders = load_processed_table("orders")
    order_items = load_processed_table("order_items")
    products = load_processed_table("products")
    sellers = load_processed_table("sellers")
    payments = load_processed_table("order_payments")

    # Agrégation des paiements par commande
    payments_agg = (
        payments.groupby("order_id", as_index=False)
        .agg(
            total_payment_value=("payment_value", "sum"),
            payment_count=("payment_sequential", "count"),
            main_payment_type=(
                "payment_type",
                lambda x: x.mode()[0] if not x.mode().empty else "unknown"
            )
        )
    )

    # Jointure orders + customers
    curated = orders.merge(
        customers,
        on="customer_id",
        how="left"
    )

    # Jointure avec les articles commandés
    curated = curated.merge(
        order_items,
        on="order_id",
        how="left"
    )

    # Jointure avec les produits
    curated = curated.merge(
        products,
        on="product_id",
        how="left"
    )

    # Jointure avec les vendeurs
    curated = curated.merge(
        sellers,
        on="seller_id",
        how="left"
    )

    # Jointure avec les paiements agrégés
    curated = curated.merge(
        payments_agg,
        on="order_id",
        how="left"
    )

    # Création de variables analytiques
    curated["order_purchase_timestamp"] = pd.to_datetime(
        curated["order_purchase_timestamp"],
        errors="coerce"
    )

    curated["order_year"] = curated["order_purchase_timestamp"].dt.year
    curated["order_month"] = curated["order_purchase_timestamp"].dt.month
    curated["order_year_month"] = (
        curated["order_purchase_timestamp"]
        .dt.to_period("M")
        .astype(str)
    )

    curated["item_total_value"] = curated["price"] + curated["freight_value"]

    return curated


def save_curated_dataset() -> pd.DataFrame:
    """Sauvegarde le dataset analytique final."""
    CURATED_DIR.mkdir(parents=True, exist_ok=True)

    curated = create_curated_dataset()
    curated.to_csv(CURATED_PATH, index=False)

    print(f"Dataset curated sauvegardé dans : {CURATED_PATH}")
    print(f"Dimensions : {curated.shape}")

    return curated


if __name__ == "__main__":
    save_curated_dataset()