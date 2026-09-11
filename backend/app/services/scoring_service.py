from app.schemas.budget import BudgetAnalysis, ScoreBreakdown
from app.schemas.flight import FlightEstimate
from app.schemas.hotel import HotelEstimate
from app.schemas.weather import WeatherEstimate


def score_destination(
    budget_analysis: BudgetAnalysis,
    flight_estimate: FlightEstimate,
    hotel_estimate: HotelEstimate,
    weather_estimate: WeatherEstimate | None,
    match_score: int,
) -> ScoreBreakdown:
    budget_fit = _score_budget_fit(budget_analysis)
    weather = _score_weather(weather_estimate)
    flight = _score_flight(flight_estimate)
    hotel = _score_hotel(hotel_estimate)
    preference = _score_preference(match_score)
    return ScoreBreakdown(
        budget_fit=budget_fit,
        weather=weather,
        flight=flight,
        hotel=hotel,
        preference=preference,
        total=budget_fit + weather + flight + hotel + preference,
    )


def _score_budget_fit(analysis: BudgetAnalysis) -> int:
    # max 30 points
    if not analysis.fits_budget:
        over_pct = abs(analysis.budget_remaining) / analysis.budget
        return 0 if over_pct > 0.10 else 5
    remaining_pct = analysis.budget_remaining / analysis.budget
    if remaining_pct >= 0.15:
        return 30
    if remaining_pct >= 0.05:
        return 22
    return 15


def _score_weather(estimate: WeatherEstimate | None) -> int:
    # max 25 points
    if estimate is None:
        return 12
    score = estimate.weather_score
    if score >= 85:
        return 25
    if score >= 70:
        return 18
    if score >= 55:
        return 11
    return 5


def _score_flight(estimate: FlightEstimate) -> int:
    # max 20 points
    price = estimate.price
    if price <= 150:
        return 20
    if price <= 180:
        return 17
    if price <= 220:
        return 13
    if price <= 260:
        return 9
    return 5


def _score_hotel(estimate: HotelEstimate) -> int:
    # max 15 points
    total = estimate.total_price
    if total <= 250:
        return 15
    if total <= 350:
        return 12
    if total <= 450:
        return 8
    return 4


def _score_preference(match_score: int) -> int:
    # max 10 points
    if match_score >= 90:
        return 10
    if match_score >= 70:
        return 7
    if match_score >= 50:
        return 4
    return 2
