from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_hotel_estimate():
    response = client.post(
        "/api/hotels/estimate",
        json={
            "destination_iata": "AGP",
            "duration_days": 7,
            "month": "September",
            "currency": "EUR",
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "destination_iata": "AGP",
        "price_per_night": 55,
        "nights": 6,
        "total_price": 330,
        "currency": "EUR",
        "hotel_quality": "budget",
        "is_mock": True,
    }
