from typing import Protocol

from app.schemas.weather import WeatherEstimate


class WeatherProvider(Protocol):
    def get_weather_estimate(self, destination_iata: str, month: str) -> WeatherEstimate:
        ...
