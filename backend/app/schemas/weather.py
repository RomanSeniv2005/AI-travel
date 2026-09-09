from pydantic import BaseModel, Field


class WeatherSearchRequest(BaseModel):
    destination_iata: str = Field(..., min_length=3)
    month: str


class WeatherEstimate(BaseModel):
    destination_iata: str
    month: str
    avg_temperature_c: int
    rain_risk: str
    weather_score: int
    is_mock: bool = True
