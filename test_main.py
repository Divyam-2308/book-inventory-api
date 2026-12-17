from fastapi.testclient import TestClient

from main import app, books


client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_list_books():
    books.clear()
    book = {
        "id": 1,
        "title": "The Hobbit",
        "author": "J.R.R. Tolkien",
        "price": 12.99,
    }

    created = client.post("/books", json=book)
    listed = client.get("/books")

    assert created.status_code == 201
    assert created.json() == book
    assert listed.status_code == 200
    assert listed.json() == [book]
