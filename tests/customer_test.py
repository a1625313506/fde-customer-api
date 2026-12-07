import pytest
from fastapi.testclient import TestClient
from database_test.main import app
import database_test.database as database
@pytest.fixture
def client(tmp_path,monkeypatch):
    test_db=tmp_path / "customers.db"
    monkeypatch.setattr(database, "DB_PATH", test_db)
    database.init_db()
    with TestClient(app) as client:
        yield client
def test_create_customer(client):
    response=client.post("/customers",json={"name":"Alice","amount":100})
    assert response.status_code == 201
    assert response.json()["name"] == "Alice"
def test_get_customers(client):
    client.post("/customers",json={"name":"Alice","amount":100})
    client.post("/customers",json={"name":"Bob","amount":200})
    response=client.get("/customers")
    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["name"] == "Alice"
    assert response.json()[1]["name"] == "Bob"
def test_get_customer_not_found(client):
    response=client.get("/customers/999")
    assert response.status_code == 404
def test_create_customer_invalid_amount(client):
    response=client.post("/customers",json={"name":"Alice","amount":-100})
    assert response.status_code == 422
def test_update_customer(client):
    create_response=client.post("/customers",json={"name":"Mike","amount":100})
    customer_id=create_response.json()["id"]
    response=client.put(f"/customers/{customer_id}",json={"name":"Mike","amount":200})
    assert response.status_code == 200
    assert response.json()["amount"] == 200
def test_delete_customer(client):
    create_response=client.post("/customers",json={"name":"Bob","amount":100})
    customer_id=create_response.json()["id"]
    response=client.delete(f"/customers/{customer_id}")
    assert response.status_code == 200
    response=client.get(f"/customers/{customer_id}")
    assert response.status_code == 404
