import os

from app.schemas.weather import WeatherEstimate

# (temp_c, rain_risk, weather_score) by destination and month
_WEATHER_DATA: dict[str, dict[str, tuple[int, str, int]]] = {
    "AGP": {
        "January":   (13, "medium", 48), "February":  (14, "medium", 50),
        "March":     (16, "low",    60), "April":     (18, "low",    70),
        "May":       (22, "low",    80), "June":      (26, "low",    88),
        "July":      (29, "low",    93), "August":    (30, "low",    91),
        "September": (27, "low",    90), "October":   (22, "medium", 75),
        "November":  (17, "medium", 58), "December":  (14, "medium", 48),
    },
    "ALC": {
        "January":   (12, "medium", 45), "February":  (13, "medium", 48),
        "March":     (15, "low",    58), "April":     (18, "low",    68),
        "May":       (22, "low",    78), "June":      (26, "low",    87),
        "July":      (30, "low",    92), "August":    (31, "low",    90),
        "September": (27, "low",    88), "October":   (22, "medium", 73),
        "November":  (17, "medium", 56), "December":  (13, "medium", 45),
    },
    "FAO": {
        "January":   (15, "medium", 52), "February":  (16, "medium", 54),
        "March":     (17, "low",    62), "April":     (19, "low",    70),
        "May":       (22, "low",    80), "June":      (25, "low",    86),
        "July":      (28, "low",    91), "August":    (28, "low",    89),
        "September": (26, "low",    87), "October":   (23, "low",    78),
        "November":  (19, "medium", 62), "December":  (16, "medium", 52),
    },
    "MLA": {
        "January":   (14, "medium", 50), "February":  (14, "medium", 52),
        "March":     (16, "medium", 58), "April":     (18, "low",    68),
        "May":       (22, "low",    78), "June":      (27, "low",    88),
        "July":      (30, "low",    93), "August":    (31, "low",    92),
        "September": (28, "low",    90), "October":   (24, "low",    80),
        "November":  (19, "medium", 65), "December":  (15, "medium", 52),
    },
    "ATH": {
        "January":   (10, "medium", 45), "February":  (11, "medium", 48),
        "March":     (14, "low",    58), "April":     (18, "low",    68),
        "May":       (23, "low",    80), "June":      (28, "low",    89),
        "July":      (33, "low",    88), "August":    (33, "low",    86),
        "September": (28, "low",    88), "October":   (22, "medium", 74),
        "November":  (16, "medium", 58), "December":  (12, "medium", 46),
    },
    "SPU": {
        "January":   (9,  "high",   38), "February":  (10, "high",   40),
        "March":     (12, "medium", 52), "April":     (16, "medium", 63),
        "May":       (20, "low",    76), "June":      (25, "low",    88),
        "July":      (29, "low",    94), "August":    (29, "low",    93),
        "September": (25, "low",    89), "October":   (19, "medium", 72),
        "November":  (14, "high",   52), "December":  (10, "high",   38),
    },
    "PMO": {
        "January":   (12, "medium", 46), "February":  (13, "medium", 50),
        "March":     (14, "medium", 56), "April":     (17, "low",    65),
        "May":       (21, "low",    76), "June":      (25, "low",    86),
        "July":      (29, "low",    92), "August":    (30, "low",    91),
        "September": (26, "low",    87), "October":   (21, "medium", 73),
        "November":  (17, "medium", 58), "December":  (13, "medium", 48),
    },
    "AYT": {
        "January":   (10, "medium", 42), "February":  (11, "medium", 44),
        "March":     (14, "medium", 54), "April":     (18, "low",    66),
        "May":       (23, "low",    78), "June":      (28, "low",    88),
        "July":      (33, "low",    90), "August":    (33, "low",    89),
        "September": (29, "low",    90), "October":   (23, "medium", 76),
        "November":  (17, "medium", 58), "December":  (12, "medium", 44),
    },
    "LIS": {
        "January":   (13, "medium", 50), "February":  (14, "medium", 54),
        "March":     (16, "medium", 60), "April":     (18, "medium", 66),
        "May":       (20, "low",    74), "June":      (23, "low",    82),
        "July":      (27, "low",    89), "August":    (28, "low",    88),
        "September": (25, "low",    85), "October":   (21, "medium", 72),
        "November":  (17, "medium", 58), "December":  (14, "medium", 50),
    },
    "PAR": {
        "January":   (5,  "medium", 35), "February":  (6,  "medium", 38),
        "March":     (10, "medium", 50), "April":     (13, "medium", 58),
        "May":       (17, "low",    66), "June":      (20, "low",    72),
        "July":      (23, "low",    78), "August":    (23, "low",    76),
        "September": (20, "low",    72), "October":   (15, "medium", 60),
        "November":  (9,  "medium", 44), "December":  (5,  "medium", 36),
    },
    "VLC": {
        "January":   (12, "medium", 48), "February":  (13, "medium", 50),
        "March":     (15, "medium", 58), "April":     (18, "low",    68),
        "May":       (21, "low",    76), "June":      (25, "low",    85),
        "July":      (28, "low",    91), "August":    (29, "low",    90),
        "September": (26, "low",    87), "October":   (21, "medium", 73),
        "November":  (16, "medium", 56), "December":  (13, "medium", 48),
    },
    "PRG": {
        "January":   (0,  "medium", 28), "February":  (2,  "medium", 32),
        "March":     (7,  "medium", 46), "April":     (12, "low",    58),
        "May":       (17, "low",    68), "June":      (21, "low",    74),
        "July":      (23, "low",    76), "August":    (23, "low",    74),
        "September": (18, "low",    68), "October":   (12, "medium", 56),
        "November":  (6,  "medium", 38), "December":  (2,  "medium", 28),
    },
    "BUD": {
        "January":   (1,  "medium", 28), "February":  (3,  "medium", 32),
        "March":     (9,  "medium", 46), "April":     (14, "low",    58),
        "May":       (19, "low",    68), "June":      (23, "low",    74),
        "July":      (26, "low",    76), "August":    (26, "low",    74),
        "September": (20, "low",    68), "October":   (14, "medium", 56),
        "November":  (7,  "medium", 38), "December":  (2,  "medium", 28),
    },
    "FCO": {
        "January":   (9,  "medium", 44), "February":  (10, "medium", 48),
        "March":     (13, "medium", 56), "April":     (16, "low",    64),
        "May":       (21, "low",    74), "June":      (25, "low",    82),
        "July":      (29, "low",    86), "August":    (29, "low",    84),
        "September": (25, "low",    82), "October":   (20, "medium", 70),
        "November":  (14, "medium", 54), "December":  (10, "medium", 44),
    },
    "KEF": {
        "January":   (-1, "high",   22), "February":  (-1, "high",   24),
        "March":     (1,  "high",   30), "April":     (4,  "medium", 38),
        "May":       (8,  "medium", 48), "June":      (11, "medium", 56),
        "July":      (13, "low",    62), "August":    (13, "low",    60),
        "September": (10, "medium", 52), "October":   (6,  "high",   38),
        "November":  (2,  "high",   26), "December":  (0,  "high",   20),
    },
    "INN": {
        "January":   (-3, "medium", 32), "February":  (-1, "medium", 36),
        "March":     (4,  "medium", 46), "April":     (9,  "low",    56),
        "May":       (14, "low",    66), "June":      (18, "low",    72),
        "July":      (21, "low",    76), "August":    (20, "low",    74),
        "September": (16, "low",    68), "October":   (10, "medium", 56),
        "November":  (3,  "medium", 38), "December":  (-1, "medium", 34),
    },
}

_DEFAULT_WEATHER: dict[str, tuple[int, str, int]] = {
    "January":   (15, "medium", 50), "February":  (16, "medium", 52),
    "March":     (18, "low",    60), "April":     (20, "low",    68),
    "May":       (23, "low",    75), "June":      (26, "low",    82),
    "July":      (29, "low",    87), "August":    (29, "low",    85),
    "September": (26, "low",    83), "October":   (22, "medium", 70),
    "November":  (18, "medium", 58), "December":  (15, "medium", 50),
}


def get_mock_weather_estimate(
    destination_iata: str,
    month: str,
) -> WeatherEstimate:
    month_data = _WEATHER_DATA.get(destination_iata, _DEFAULT_WEATHER)
    temp_c, rain_risk, weather_score = month_data.get(month, (20, "medium", 65))

    return WeatherEstimate(
        destination_iata=destination_iata,
        month=month,
        avg_temperature_c=temp_c,
        rain_risk=rain_risk,
        weather_score=weather_score,
    )


def get_weather_estimate(destination_iata: str, month: str) -> WeatherEstimate:
    if os.getenv("USE_REAL_WEATHER", "false").lower() == "true":
        from app.providers.open_meteo_provider import OpenMeteoProvider
        try:
            return OpenMeteoProvider().get_weather_estimate(destination_iata, month)
        except Exception:
            pass
    return get_mock_weather_estimate(destination_iata, month)
