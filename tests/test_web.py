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
