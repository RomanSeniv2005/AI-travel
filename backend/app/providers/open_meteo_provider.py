from datetime import date, timedelta

import httpx

from app.data.airport_coords import AIRPORT_COORDS
from app.schemas.weather import WeatherEstimate

_ARCHIVE_URL = "https://archive-api.open-meteo.com/v1/archive"

_MONTH_NUMBERS: dict[str, int] = {
    "January": 1, "February": 2, "March": 3, "April": 4,
    "May": 5, "June": 6, "July": 7, "August": 8,
    "September": 9, "October": 10, "November": 11, "December": 12,
}


class OpenMeteoProvider:
    def get_weather_estimate(self, destination_iata: str, month: str) -> WeatherEstimate:
        coords = AIRPORT_COORDS.get(destination_iata.upper())
        if coords is None:
            raise ValueError(f"No coordinates for IATA code: {destination_iata}")

        lat, lon = coords
        avg_temp, avg_precip = self._fetch_monthly_averages(lat, lon, month)

        return WeatherEstimate(
            destination_iata=destination_iata.upper(),
            month=month,
            avg_temperature_c=round(avg_temp),
            rain_risk=_rain_risk(avg_precip),
            weather_score=_weather_score(avg_temp, avg_precip),
            is_mock=False,
        )

    def _fetch_monthly_averages(
        self, lat: float, lon: float, month: str
    ) -> tuple[float, float]:
        month_num = _MONTH_NUMBERS[month]
        today = date.today()

        all_temps: list[float] = []
        all_precip: list[float] = []

        for years_back in range(1, 4):
            year = today.year - years_back
            start, end = _month_date_range(year, month_num)
            try:
                response = httpx.get(
                    _ARCHIVE_URL,
                    params={
                        "latitude": lat,
                        "longitude": lon,
                        "start_date": start,
                        "end_date": end,
                        "daily": "temperature_2m_mean,precipitation_sum",
                        "timezone": "auto",
                    },
                    timeout=10.0,
                )
                response.raise_for_status()
                daily = response.json().get("daily", {})
                all_temps += [t for t in daily.get("temperature_2m_mean", []) if t is not None]
                all_precip += [p for p in daily.get("precipitation_sum", []) if p is not None]
            except Exception:
                continue

        avg_temp = sum(all_temps) / len(all_temps) if all_temps else 15.0
        avg_precip = sum(all_precip) / len(all_precip) if all_precip else 2.0
        return avg_temp, avg_precip


def _month_date_range(year: int, month_num: int) -> tuple[str, str]:
    start = date(year, month_num, 1)
    if month_num == 12:
        end = date(year, 12, 31)
    else:
        end = date(year, month_num + 1, 1) - timedelta(days=1)
    return start.isoformat(), end.isoformat()


def _rain_risk(avg_daily_precip_mm: float) -> str:
    if avg_daily_precip_mm < 1.5:
        return "low"
    if avg_daily_precip_mm < 4.0:
        return "medium"
    return "high"


def _weather_score(avg_temp: float, avg_precip: float) -> int:
    # Temperature score (10–65): optimal near 24°C
    temp_score = max(10, min(65, int(65 - abs(avg_temp - 24) * 2.5)))
    # Precipitation score (5–35): lower is better
    precip_score = max(5, min(35, int(35 - avg_precip * 5)))
    return temp_score + precip_score
