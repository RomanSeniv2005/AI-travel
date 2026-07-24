from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_parse_travel_request():
    response = client.post(
        "/api/travel/request",
        json={
            "message": "I want a warm beach destination under €700 from Warsaw in September for 7 days."
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["origin"] == "Warsaw"
    assert data["budget"] == 700
    assert data["currency"] == "EUR"
    assert data["duration_days"] == 7
    assert data["month"] == "September"
    assert data["preferences"]["climate"] == "warm"
    assert data["preferences"]["trip_type"] == "beach"
    assert data["missing_fields"] == []


def test_parse_travel_request_with_missing_fields():
    response = client.post(
        "/api/travel/request",
        json={
            "message": "I want a beach destination."
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "origin" in data["missing_fields"]
    assert "budget" in data["missing_fields"]
    assert "duration_days" in data["missing_fields"]
    assert "month" in data["missing_fields"]