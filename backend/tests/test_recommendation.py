from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

FULL_REQUEST = "I want a warm beach destination under €700 from Warsaw in September for 7 days."


def test_travel_plan_has_recommendation():
    response = client.post("/api/travel/plan", json={"message": FULL_REQUEST})
    assert response.status_code == 200
    data = response.json()
    assert data["recommendation"] is not None
    rec = data["recommendation"]
    assert rec["city"]
    assert rec["country"]
    assert rec["iata_code"]
    assert rec["budget_analysis"]["total_cost"] > 0
    assert rec["score_breakdown"]["total"] > 0
    assert len(rec["reasons"]) > 0


def test_recommendation_has_alternatives():
    response = client.post("/api/travel/plan", json={"message": FULL_REQUEST})
    data = response.json()
    rec = data["recommendation"]
    # best destination should not appear in alternatives
    alt_codes = [a["iata_code"] for a in rec["alternatives"]]
    assert rec["iata_code"] not in alt_codes


def test_recommendation_best_has_highest_score():
    response = client.post("/api/travel/plan", json={"message": FULL_REQUEST})
    data = response.json()
    rec = data["recommendation"]
    best_score = rec["score_breakdown"]["total"]
    for alt in rec["alternatives"]:
        assert best_score >= alt["total_score"]


def test_candidate_destinations_have_budget_and_score():
    response = client.post("/api/travel/plan", json={"message": FULL_REQUEST})
    data = response.json()
    for dest in data["candidate_destinations"]:
        assert dest["budget_analysis"] is not None
        assert dest["score_breakdown"] is not None
        assert dest["score_breakdown"]["total"] > 0


def test_clarification_has_no_recommendation():
    response = client.post(
        "/api/travel/plan",
        json={"message": "I want a beach destination."},
    )
    data = response.json()
    assert data["next_action"] == "ask_clarification"
    assert data["recommendation"] is None
