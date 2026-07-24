from pydantic import BaseModel, Field


class TravelRequestCreate(BaseModel):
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