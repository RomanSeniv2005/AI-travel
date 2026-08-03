from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_flight_estimate_from_warsaw_to_agp():
    response = client.post(
        "/api/flights/estimate",
        json={
            "origin_city": "Warsaw",
            "destination_iata": "AGP",
            "month": "September",
            "duration_days": 7,
            "currency": "EUR",
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "origin_city": "Warsaw",
        "origin_iata": "WAW",
        "destination_iata": "AGP",
        "price": 180,
        "currency": "EUR",
        "stops": 0,
        "airline": "Mock Ryanair",
        "is_mock": True,
    }


def test_flight_estimate_unknown_origin():
    response = client.post(
        "/api/flights/estimate",
        json={
            "origin_city": "Berlin",
            "destination_iata": "AGP",
        },
    )

    assert response.status_code == 200
    assert response.json()["origin_iata"] == "UNKNOWN"
