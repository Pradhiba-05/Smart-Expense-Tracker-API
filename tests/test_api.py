import json
from pathlib import Path

from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)

DATA_FILE = Path("expenses.json")


def setup_function():
    """Reset the JSON file before each test."""
    with open(DATA_FILE, "w") as file:
        json.dump([], file)


def test_add_expense():
    response = client.post(
        "/expenses",
        json={
            "title": "Pizza",
            "amount": 250,
            "category": "Food",
            "date": "2026-07-31"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["title"] == "Pizza"
    assert data["amount"] == 250
    assert data["category"] == "Food"


def test_get_all_expenses():
    client.post(
        "/expenses",
        json={
            "title": "Book",
            "amount": 500,
            "category": "Education",
            "date": "2026-07-31"
        }
    )

    response = client.get("/expenses")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_filter_by_category():
    client.post(
        "/expenses",
        json={
            "title": "Burger",
            "amount": 150,
            "category": "Food",
            "date": "2026-07-31"
        }
    )

    response = client.get("/expenses/category/Food")

    assert response.status_code == 200
    assert response.json()[0]["category"] == "Food"


def test_total_expenses():
    client.post(
        "/expenses",
        json={
            "title": "Milk",
            "amount": 80,
            "category": "Grocery",
            "date": "2026-07-31"
        }
    )

    client.post(
        "/expenses",
        json={
            "title": "Rice",
            "amount": 120,
            "category": "Grocery",
            "date": "2026-07-31"
        }
    )

    response = client.get("/expenses/total")

    assert response.status_code == 200
    assert response.json()["total"] == 200


def test_total_by_category():
    client.post(
        "/expenses",
        json={
            "title": "Movie",
            "amount": 300,
            "category": "Entertainment",
            "date": "2026-07-31"
        }
    )

    response = client.get("/expenses/total/Entertainment")

    assert response.status_code == 200
    assert response.json()["total"] == 300


def test_delete_expense():
    client.post(
        "/expenses",
        json={
            "title": "Coffee",
            "amount": 100,
            "category": "Food",
            "date": "2026-07-31"
        }
    )

    response = client.delete("/expenses/1")

    assert response.status_code == 200
    assert response.json()["message"] == "Expense deleted successfully."