from pydantic import BaseModel, Field


class HotelSearchRequest(BaseModel):
    destination_iata: str = Field(..., min_length=3)
    duration_days: int
    month: str | None = None
    currency: str = "EUR"


class HotelEstimate(BaseModel):
    destination_iata: str
    price_per_night: int
    nights: int
    total_price: int
    currency: str
    hotel_quality: str
    is_mock: bool = True
