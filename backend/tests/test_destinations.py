from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_warm_beach_destination_search():
    response = client.post(
        "/api/destinations/search",
        json={
            "month": "September",
            "budget": 700,
            "preferences": {"climate": "warm", "trip_type": "beach"},
            "limit": 5,
        },
    )

    assert response.status_code == 200
    destinations = response.json()

    assert len(destinations) == 5
    assert destinations[0]["city"] == "Antalya"
    assert destinations[0]["match_score"] == 100
    assert "beach" in destinations[0]["tags"]
    assert destinations[0]["match_reasons"]


def test_city_destination_search():
    response = client.post(
        "/api/destinations/search",
        json={
            "month": "May",
            "budget": 900,
            "preferences": {"trip_type": "city"},
        },
    )

    assert response.status_code == 200
    destinations = response.json()

    assert destinations
    assert destinations[0]["city"] in {"Prague", "Budapest", "Rome", "Valencia", "Lisbon", "Athens"}
    assert "city" in destinations[0]["tags"]
    assert destinations[0]["match_score"] >= 50


def test_limit_parameter():
    response = client.post(
        "/api/destinations/search",
        json={"preferences": {"climate": "warm"}, "limit": 2},
    )

    assert response.status_code == 200
    assert len(response.json()) == 2
