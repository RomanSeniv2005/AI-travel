from pydantic import BaseModel, Field


class FlightSearchRequest(BaseModel):
    origin_city: str = Field(..., min_length=1)
    destination_iata: str = Field(..., min_length=3)
    month: str | None = None
    duration_days: int | None = None
    currency: str = "EUR"


class FlightEstimate(BaseModel):
    origin_city: str
    origin_iata: str
    destination_iata: str
    price: int
    currency: str
    stops: int
    airline: str
    is_mock: bool = True
