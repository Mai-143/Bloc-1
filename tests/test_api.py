import sys
from pathlib import Path

from fastapi.testclient import TestClient


PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

from api.main import app  # noqa: E402


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_kpis_endpoint_returns_expected_keys():
    response = client.get("/api/v1/kpis")

    assert response.status_code == 200

    data = response.json()

    assert "total_orders" in data
    assert "total_customers" in data
    assert "total_sellers" in data
    assert "total_products" in data
    assert "total_revenue" in data
    assert "average_order_value" in data


def test_kpis_endpoint_returns_positive_values():
    response = client.get("/api/v1/kpis")

    assert response.status_code == 200

    data = response.json()

    assert data["total_orders"] > 0
    assert data["total_customers"] > 0
    assert data["total_sellers"] > 0
    assert data["total_products"] > 0
    assert data["total_revenue"] > 0
    assert data["average_order_value"] > 0


def test_revenue_by_state_endpoint():
    response = client.get("/api/v1/revenue-by-state?limit=5")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) <= 5

    if data:
        assert "customer_state" in data[0]
        assert "total_revenue" in data[0]
        assert "total_orders" in data[0]


def test_orders_endpoint_limit():
    response = client.get("/api/v1/orders?limit=5")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) <= 5