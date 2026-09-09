from fastapi import APIRouter

from app.schemas.weather import WeatherEstimate, WeatherSearchRequest
from app.services.weather_service import get_mock_weather_estimate


router = APIRouter(prefix="/api/weather", tags=["weather"])


@router.post("/estimate", response_model=WeatherEstimate)
def estimate_weather(payload: WeatherSearchRequest):
    return get_mock_weather_estimate(
        destination_iata=payload.destination_iata,
        month=payload.month,
    )
