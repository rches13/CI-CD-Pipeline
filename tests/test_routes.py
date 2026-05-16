import pytest
from app import create_app


@pytest.fixture()
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_health(client):
    res = client.get("/")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"


def test_list_tasks_empty(client):
    res = client.get("/tasks")
    assert res.status_code == 200
    assert res.get_json() == []


def test_create_task(client):
    res = client.post("/tasks", json={"title": "Buy milk"})
    assert res.status_code == 201
    data = res.get_json()
    assert data["title"] == "Buy milk"
    assert data["done"] is False
    assert "id" in data


def test_create_task_missing_title(client):
    res = client.post("/tasks", json={})
    assert res.status_code == 400


def test_get_task(client):
    created = client.post("/tasks", json={"title": "Read book"}).get_json()
    res = client.get(f"/tasks/{created['id']}")
    assert res.status_code == 200
    assert res.get_json()["title"] == "Read book"


def test_get_task_not_found(client):
    res = client.get("/tasks/999")
    assert res.status_code == 404


def test_update_task(client):
    created = client.post("/tasks", json={"title": "Draft email"}).get_json()
    res = client.patch(f"/tasks/{created['id']}", json={"done": True})
    assert res.status_code == 200
    assert res.get_json()["done"] is True


def test_delete_task(client):
    created = client.post("/tasks", json={"title": "Clean desk"}).get_json()
    res = client.delete(f"/tasks/{created['id']}")
    assert res.status_code == 200
    assert client.get(f"/tasks/{created['id']}").status_code == 404
