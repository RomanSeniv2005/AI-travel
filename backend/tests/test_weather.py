from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_weather_estimate_agp_september():
    response = client.post(
        "/api/weather/estimate",
        json={"destination_iata": "AGP", "month": "September"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["destination_iata"] == "AGP"
    assert data["month"] == "September"
    assert data["avg_temperature_c"] == 27
    assert data["rain_risk"] == "low"
    assert data["weather_score"] == 90
    assert data["is_mock"] is True


def test_weather_estimate_unknown_destination_falls_back_to_default():
    response = client.post(
        "/api/weather/estimate",
        json={"destination_iata": "XYZ", "month": "July"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["destination_iata"] == "XYZ"
    assert data["avg_temperature_c"] == 29
    assert data["rain_risk"] == "low"
    assert data["weather_score"] == 87
    assert data["is_mock"] is True


def test_travel_plan_includes_weather_estimate():
    response = client.post(
        "/api/travel/plan",
        json={"message": "I want a warm beach destination under €700 from Warsaw in September for 7 days."},
    )
    assert response.status_code == 200
    data = response.json()
    destinations = data["candidate_destinations"]
    assert len(destinations) > 0
    first = destinations[0]
    assert first["weather_estimate"] is not None
    assert first["weather_estimate"]["month"] == "September"
    assert first["weather_estimate"]["avg_temperature_c"] > 0
    assert first["weather_estimate"]["rain_risk"] in ("low", "medium", "high")
    assert 0 <= first["weather_estimate"]["weather_score"] <= 100
