import pytest

from app import create_app


@pytest.fixture
def client(store):
    app = create_app(store)
    app.config["TESTING"] = True
    return app.test_client()


def test_overview_get_serves_workspace(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Smart Warehouse" in response.data


def test_inventory_get_lists_registered_products(client):
    response = client.get("/inventory")

    assert b"Monitor" in response.data
    assert b"Physical" in response.data


def test_update_order_shipment_and_return_records_balances(client, store):
    response = client.post("/orders", data={"qty:MON": "4", "priority": "High"})
    assert response.location == "/orders/1"
    assert client.post("/orders/1/reserve").status_code == 303
    assert client.post("/orders/1/ship", data={"qty:MON": "2"}).status_code == 303
    assert client.post("/orders/1/ship-all").status_code == 303

    page = client.post("/orders/1/return", data={"qty:MON": "1"}, follow_redirects=True)

    assert b"Partially returned" in page.data
    assert store.stock("MON").physical == 97


def test_receive_invalid_form_explains_error_without_change(client, store):
    response = client.post("/inventory/receive", data={"sku": "MON", "count": "half"})

    assert response.status_code == 400
    assert b"whole number" in response.data
    assert store.stock("MON").available == 100


def test_reset_demo_explicit_post_replaces_only_current_workspace(client, store):
    assert client.get("/demo/reset").status_code == 405

    response = client.post("/demo/reset", follow_redirects=True)

    assert b"Replenishment watch" in response.data
    assert b"MON-24" in client.get("/inventory").data
    assert set(store.inventory) == {"MON", "KEY"}
