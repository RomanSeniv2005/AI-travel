from pydantic import BaseModel, Field
from typing import Literal

from app.schemas.budget import BudgetAnalysis, ScoreBreakdown
from app.schemas.destination import ScoredDestination
from app.schemas.flight import FlightEstimate
from app.schemas.hotel import HotelEstimate
from app.schemas.recommendation import Recommendation
from app.schemas.weather import WeatherEstimate


class TravelRequestCreate(BaseModel):
    message: str = Field(..., min_length=3)


class TravelPlanRequest(BaseModel):
    message: str = Field(..., min_length=3)


class TravelPreferences(BaseModel):
    climate: str | None = None
    trip_type: str | None = None


class ParsedTravelRequest(BaseModel):
    origin: str | None = None
    budget: int | None = None
    currency: str | None = None
    duration_days: int | None = None
    month: str | None = None
    preferences: TravelPreferences
    missing_fields: list[str]


class TravelPlanDestination(ScoredDestination):
    flight_estimate: FlightEstimate | None = None
    hotel_estimate: HotelEstimate | None = None
    weather_estimate: WeatherEstimate | None = None
    budget_analysis: BudgetAnalysis | None = None
    score_breakdown: ScoreBreakdown | None = None


class TravelPlanResponse(BaseModel):
    parsed_request: ParsedTravelRequest
    candidate_destinations: list[TravelPlanDestination]
    next_action: Literal["ask_clarification", "show_candidate_destinations"]
    recommendation: Recommendation | None = None
