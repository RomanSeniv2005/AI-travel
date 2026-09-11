from app.schemas.flight import FlightEstimate
from app.schemas.hotel import HotelEstimate
from app.services.budget_service import calculate_budget_analysis
from app.services.scoring_service import score_destination
from app.services.weather_service import get_mock_weather_estimate


def _make_flight(price: int) -> FlightEstimate:
    return FlightEstimate(
        origin_city="Warsaw",
        origin_iata="WAW",
        destination_iata="AYT",
        price=price,
        currency="EUR",
        stops=0,
        airline="Mock Airlines",
    )


def _make_hotel(total_price: int, nights: int = 6) -> HotelEstimate:
    return HotelEstimate(
        destination_iata="AYT",
        price_per_night=total_price // nights,
        nights=nights,
        total_price=total_price,
        currency="EUR",
        hotel_quality="budget",
    )


def test_budget_analysis_fits_budget():
    flight = _make_flight(220)
    hotel = _make_hotel(372)
    # local: 15 * 7 = 105 → total = 697
    analysis = calculate_budget_analysis(flight, hotel, "low", 7, 700)
    assert analysis.flight_cost == 220
    assert analysis.hotel_cost == 372
    assert analysis.local_spending == 105
    assert analysis.total_cost == 697
    assert analysis.budget_remaining == 3
    assert analysis.fits_budget is True


def test_budget_analysis_over_budget():
    flight = _make_flight(300)
    hotel = _make_hotel(400)
    # local: 25 * 7 = 175 → total = 875
    analysis = calculate_budget_analysis(flight, hotel, "medium", 7, 700)
    assert analysis.total_cost == 875
    assert analysis.budget_remaining == -175
    assert analysis.fits_budget is False


def test_score_destination_produces_total():
    flight = _make_flight(220)
    hotel = _make_hotel(372)
    analysis = calculate_budget_analysis(flight, hotel, "low", 7, 700)
    weather = get_mock_weather_estimate("AYT", "September")
    breakdown = score_destination(analysis, flight, hotel, weather, match_score=100)
    assert breakdown.total == (
        breakdown.budget_fit
        + breakdown.weather
        + breakdown.flight
        + breakdown.hotel
        + breakdown.preference
    )
    assert 0 <= breakdown.total <= 100


def test_score_high_budget_remaining_gets_max_budget_fit():
    flight = _make_flight(100)
    hotel = _make_hotel(200)
    # local: 15 * 7 = 105 → total = 405, remaining = 595 (84% of 1000)
    analysis = calculate_budget_analysis(flight, hotel, "low", 7, 1000)
    weather = get_mock_weather_estimate("AYT", "September")
    breakdown = score_destination(analysis, flight, hotel, weather, match_score=100)
    assert breakdown.budget_fit == 30
