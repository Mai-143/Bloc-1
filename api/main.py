from fastapi import FastAPI
import pandas as pd

app = FastAPI()

# Load dataset
df = pd.read_csv("data/curated/ecommerce_curated.csv")


@app.get("/")
def home():
    return {"message": "E-commerce Analytics API"}


@app.get("/orders")
def total_orders():
    return {
        "total_orders": int(df["order_id"].nunique())
    }


@app.get("/customers")
def total_customers():
    return {
        "total_customers": int(df["customer_id"].nunique())
    }


@app.get("/revenue")
def total_revenue():
    return {
        "total_revenue": float(df["payment_value"].sum())
    }