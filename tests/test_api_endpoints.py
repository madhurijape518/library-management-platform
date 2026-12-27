import pytest
from app import create_app
from database.db import db


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        db.reset()
        yield client
        db.reset()


def test_healthcheck_endpoint(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data["status"] == "UP"
    assert "Enterprise Smart Library" in json_data["service"]


def test_api_list_books(client):
    response = client.get("/api/books")
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data["count"] >= 2


def test_api_borrow_endpoint(client):
    payload = {"user_id": "U101", "book_id": "B001"}
    response = client.post("/api/borrow", json=payload)
    assert response.status_code == 200
    assert response.get_json()["message"] == "Book checked out successfully"


def test_api_list_users(client):
    response = client.get("/api/users")
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data["count"] == 2
    assert len(json_data["users"]) == 2


def test_api_list_loans(client):
    response = client.get("/api/loans")
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data["count"] == 0
    assert json_data["active_count"] == 0
    assert json_data["loans"] == []


def test_api_add_book(client):
    payload = {
        "book_id": "B003",
        "title": "Python Programming",
        "author": "Mark Lutz",
        "isbn": "978-0596009250",
        "total_copies": 4
    }

    response = client.post("/api/books", json=payload)

    assert response.status_code == 201
    json_data = response.get_json()
    assert json_data["message"] == "Book added successfully"
    assert json_data["book"]["book_id"] == "B003"


def test_api_add_member(client):
    payload = {
        "user_id": "U103",
        "name": "Test Student",
        "email": "test.student@university.edu",
        "role": "Student"
    }

    response = client.post("/api/users", json=payload)

    assert response.status_code == 201
    json_data = response.get_json()
    assert json_data["message"] == "User registered successfully"
    assert json_data["user"]["user_id"] == "U103"
