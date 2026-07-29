from pydantic import BaseModel, Field
from typing import Literal

from app.schemas.destination import ScoredDestination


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


class TravelPlanResponse(BaseModel):
    parsed_request: ParsedTravelRequest
    candidate_destinations: list[ScoredDestination]
    next_action: Literal["ask_clarification", "show_candidate_destinations"]
