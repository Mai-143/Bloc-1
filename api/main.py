from pathlib import Path

import pandas as pd
from fastapi import FastAPI, HTTPException, Query


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CURATED_DATA_PATH = PROJECT_ROOT / "data" / "curated" / "ecommerce_curated.csv"


app = FastAPI(
    title="Olist Data Platform API",
    description="API analytique permettant d'exposer les indicateurs e-commerce issus du dataset Olist.",
    version="1.0.0"
)


def load_curated_data() -> pd.DataFrame:
    """
    Charge le dataset analytique final.
    """
    if not CURATED_DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset curated introuvable : {CURATED_DATA_PATH}. "
            "Veuillez exécuter le pipeline ETL avec : python etl/main.py"
        )

    df = pd.read_csv(CURATED_DATA_PATH)

    # Sécurisation des types numériques utiles
    numeric_columns = [
        "total_payment_value",
        "item_total_value",
        "price",
        "freight_value"
    ]

    for column in numeric_columns:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    return df


@app.get("/")
def root():
    return {
        "message": "Bienvenue sur l'API Olist Data Platform",
        "documentation": "/docs",
        "health": "/health"
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "message": "L'API fonctionne correctement."
    }


@app.get("/api/v1/kpis")
def get_kpis():
    """
    Retourne les principaux indicateurs e-commerce.
    """
    try:
        df = load_curated_data()
    except FileNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))

    total_orders = int(df["order_id"].nunique())
    total_customers = int(df["customer_id"].nunique())
    total_sellers = int(df["seller_id"].nunique())
    total_products = int(df["product_id"].nunique())

    total_revenue = float(df.drop_duplicates("order_id")["total_payment_value"].sum())
    average_order_value = total_revenue / total_orders if total_orders else 0

    return {
        "total_orders": total_orders,
        "total_customers": total_customers,
        "total_sellers": total_sellers,
        "total_products": total_products,
        "total_revenue": round(total_revenue, 2),
        "average_order_value": round(average_order_value, 2)
    }


@app.get("/api/v1/orders")
def get_orders(limit: int = Query(10, ge=1, le=100)):
    """
    Retourne un échantillon de commandes.
    """
    try:
        df = load_curated_data()
    except FileNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))

    columns = [
        "order_id",
        "customer_id",
        "order_status",
        "order_purchase_timestamp",
        "customer_state",
        "product_category_name",
        "total_payment_value",
        "main_payment_type"
    ]

    available_columns = [column for column in columns if column in df.columns]

    return df[available_columns].head(limit).to_dict(orient="records")


@app.get("/api/v1/revenue-by-state")
def get_revenue_by_state(limit: int = Query(10, ge=1, le=30)):
    """
    Retourne le chiffre d'affaires par État client.
    """
    try:
        df = load_curated_data()
    except FileNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))

    revenue_by_state = (
        df.drop_duplicates("order_id")
        .groupby("customer_state", as_index=False)
        .agg(
            total_revenue=("total_payment_value", "sum"),
            total_orders=("order_id", "nunique")
        )
        .sort_values(by="total_revenue", ascending=False)
        .head(limit)
    )

    revenue_by_state["total_revenue"] = revenue_by_state["total_revenue"].round(2)

    return revenue_by_state.to_dict(orient="records")


@app.get("/api/v1/orders-by-month")
def get_orders_by_month():
    """
    Retourne le nombre de commandes par mois.
    """
    try:
        df = load_curated_data()
    except FileNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))

    orders_by_month = (
        df.drop_duplicates("order_id")
        .groupby("order_year_month", as_index=False)
        .agg(total_orders=("order_id", "nunique"))
        .sort_values(by="order_year_month")
    )

    return orders_by_month.to_dict(orient="records")


@app.get("/api/v1/revenue-by-month")
def get_revenue_by_month():
    """
    Retourne le chiffre d'affaires mensuel.
    """
    try:
        df = load_curated_data()
    except FileNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))

    revenue_by_month = (
        df.drop_duplicates("order_id")
        .groupby("order_year_month", as_index=False)
        .agg(
            total_revenue=("total_payment_value", "sum"),
            total_orders=("order_id", "nunique")
        )
        .sort_values(by="order_year_month")
    )

    revenue_by_month["total_revenue"] = revenue_by_month["total_revenue"].round(2)

    return revenue_by_month.to_dict(orient="records")


@app.get("/api/v1/top-products")
def get_top_products(limit: int = Query(10, ge=1, le=50)):
    """
    Retourne les catégories de produits les plus rentables.
    """
    try:
        df = load_curated_data()
    except FileNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))

    top_products = (
        df.groupby("product_category_name", as_index=False)
        .agg(
            total_revenue=("item_total_value", "sum"),
            total_items=("order_item_id", "count")
        )
        .sort_values(by="total_revenue", ascending=False)
        .head(limit)
    )

    top_products["total_revenue"] = top_products["total_revenue"].round(2)

    return top_products.to_dict(orient="records")


@app.get("/api/v1/top-sellers")
def get_top_sellers(limit: int = Query(10, ge=1, le=50)):
    """
    Retourne les vendeurs les plus performants.
    """
    try:
        df = load_curated_data()
    except FileNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))

    top_sellers = (
        df.groupby(["seller_id", "seller_city", "seller_state"], as_index=False)
        .agg(
            total_revenue=("item_total_value", "sum"),
            total_items=("order_item_id", "count")
        )
        .sort_values(by="total_revenue", ascending=False)
        .head(limit)
    )

    top_sellers["total_revenue"] = top_sellers["total_revenue"].round(2)

    return top_sellers.to_dict(orient="records")
# uvicorn api.main:app --reload