from pydantic import BaseModel, Field


class DestinationSearchPreferences(BaseModel):
    climate: str | None = None
    trip_type: str | None = None


class DestinationSearchRequest(BaseModel):
    month: str | None = None
    budget: int | None = None
    preferences: DestinationSearchPreferences = Field(
        default_factory=DestinationSearchPreferences
    )
    limit: int = Field(default=5, ge=1, le=20)


class Destination(BaseModel):
    city: str
    country: str
    iata_code: str
    tags: list[str]
    cost_level: str
    best_months: list[str]


class ScoredDestination(Destination):
    match_score: int
    match_reasons: list[str]