
import pytest
from fastapi.testclient import TestClient

from main import create_app


@pytest.fixture
def client():
    app = create_app()
    return TestClient(app)


def test_checkout_success(client):

    response = client.post(
        "/checkout",
        json={
            "isbn": "1001",
            "borrower_name": "Aravind"
        }
    )

    assert response.status_code == 200
    assert response.json()["borrower_name"] == "Aravind"


def test_checkout_no_copies_available(client):

    payload = {
        "isbn": "1001",
        "borrower_name": "Aravind"
    }

    first = client.post("/checkout", json=payload)
    second = client.post("/checkout", json=payload)

    assert first.status_code == 200
    assert second.status_code == 409


def test_unknown_loan(client):

    response = client.get("/loans/UNKNOWN123")

    assert response.status_code == 404
    assert "Loan not found" in response.json()["detail"]


def test_search_ranking(client):

    response = client.get(
        "/books/search",
        params={"q": "Python"}
    )

    assert response.status_code == 200

    results = response.json()

    assert len(results) > 1
    assert results[0]["title"] == "Python"
    assert results[0]["score"] == 10

    scores = [book["score"] for book in results]

    assert scores == sorted(scores, reverse=True)


def test_search_exact_match_before_partial(client):

    response = client.get(
        "/books/search",
        params={"q": "Python Programming"}
    )

    results = response.json()

    assert results[0]["title"] == "Python Programming"
    assert results[0]["score"] == 10
