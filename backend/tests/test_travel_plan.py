from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_travel_plan_returns_candidate_destinations():
    response = client.post(
        "/api/travel/plan",
        json={
            "message": "I want a warm beach destination under €700 from Warsaw in September for 7 days."
        },
    )

    assert response.status_code == 200
    data = response.json()

    assert data["parsed_request"]["missing_fields"] == []
    assert data["candidate_destinations"]
    assert data["candidate_destinations"][0]["city"] == "Antalya"
    assert data["next_action"] == "show_candidate_destinations"


def test_travel_plan_asks_for_clarification_when_fields_are_missing():
    response = client.post(
        "/api/travel/plan",
        json={"message": "I want a beach destination."},
    )

    assert response.status_code == 200
    data = response.json()

    assert data["parsed_request"]["missing_fields"]
    assert data["candidate_destinations"] == []
    assert data["next_action"] == "ask_clarification"
