from app.schemas.flight import FlightEstimate


ORIGIN_IATA_CODES = {
    "warsaw": "WAW",
    "krakow": "KRK",
    "gdansk": "GDN",
    "katowice": "KTW",
    "wroclaw": "WRO",
    "poznan": "POZ",
    "kyiv": "KBP",
    "kiev": "KBP",
    "lviv": "LWO",
}

WARSAW_PRICES = {
    "AGP": 180,
    "ALC": 160,
    "FAO": 210,
    "MLA": 190,
    "ATH": 170,
    "SPU": 150,
    "PMO": 200,
    "AYT": 220,
    "LIS": 230,
    "PAR": 140,
}

DEFAULT_PRICES = {
    "AGP": 210,
    "ALC": 190,
    "FAO": 240,
    "MLA": 220,
    "ATH": 210,
    "SPU": 190,
    "PMO": 230,
    "AYT": 250,
    "LIS": 260,
    "PAR": 180,
}

AIRLINES = {
    "AGP": "Mock Ryanair",
    "ALC": "Mock Wizz Air",
    "FAO": "Mock TAP",
    "MLA": "Mock Malta Air",
    "ATH": "Mock Aegean",
    "SPU": "Mock Croatia Airlines",
    "PMO": "Mock ITA Airways",
    "AYT": "Mock SunExpress",
    "LIS": "Mock TAP",
    "PAR": "Mock Air France",
}

MONTH_MULTIPLIERS = {
    "june": 1.15,
    "july": 1.35,
    "august": 1.30,
    "september": 1.00,
    "october": 0.95,
    "november": 0.90,
    "december": 1.20,
}


def get_mock_flight_estimate(
    origin_city: str,
    destination_iata: str,
    month: str | None = None,
    duration_days: int | None = None,
    currency: str = "EUR",
) -> FlightEstimate:
    """Return a deterministic flight estimate without calling an external API."""
    normalized_origin = origin_city.strip().casefold()
    origin_iata = ORIGIN_IATA_CODES.get(normalized_origin, "UNKNOWN")
    normalized_destination = destination_iata.strip().upper()

    if origin_iata == "WAW":
        base_price = WARSAW_PRICES.get(normalized_destination, 250)
    else:
        base_price = DEFAULT_PRICES.get(normalized_destination, 260)

    month_multiplier = MONTH_MULTIPLIERS.get(
        month.strip().casefold() if month else "", 1.00
    )
    duration_multiplier = _duration_multiplier(duration_days)
    price = round(base_price * month_multiplier * duration_multiplier)

    return FlightEstimate(
        origin_city=origin_city,
        origin_iata=origin_iata,
        destination_iata=normalized_destination,
        price=price,
        currency=currency,
        stops=0 if price <= 190 else 1,
        airline=AIRLINES.get(normalized_destination, "Mock Airlines"),
    )


def _duration_multiplier(duration_days: int | None) -> float:
    if duration_days is None or duration_days <= 8:
        return 1.00 if duration_days is None or duration_days > 4 else 1.05

    return 1.10
