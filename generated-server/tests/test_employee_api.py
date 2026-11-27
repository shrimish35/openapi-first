import pytest
from fastapi.testclient import TestClient

from openapi_server.impl.employee_api import employees


@pytest.fixture(autouse=True)
def clear_employees():
    employees.clear()
    yield
    employees.clear()


def test_get_employees_initially_empty(client: TestClient):
    response = client.get("/employees")
    assert response.status_code == 200
    assert response.json() == []


def test_create_and_list_employees(client: TestClient):
    first = {"name": "Alex", "department": "Engineering", "salary": 50000}
    second = {"name": "Sam", "department": "Sales", "salary": 0}

    first_response = client.post("/employees", json=first)
    second_response = client.post("/employees", json=second)

    assert first_response.status_code == 201
    assert first_response.json() == {"id": 1, **first}
    assert second_response.status_code == 201
    assert second_response.json() == {"id": 2, **second}
    assert client.get("/employees").json() == [first_response.json(), second_response.json()]


@pytest.mark.parametrize(
    "payload",
    [
        {"name": "", "department": "Engineering", "salary": 1},
        {"name": "Alex", "department": "Engineering", "salary": -1},
        {"name": "Alex", "department": "Engineering"},
    ],
)
def test_create_employee_rejects_invalid_input(client: TestClient, payload: dict):
    assert client.post("/employees", json=payload).status_code == 422
    assert client.get("/employees").json() == []

