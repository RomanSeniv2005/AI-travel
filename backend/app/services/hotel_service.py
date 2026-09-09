from app.schemas.hotel import HotelEstimate


BASE_PRICES = {
    "AGP": 55,
    "ALC": 50,
    "FAO": 60,
    "MLA": 70,
    "ATH": 65,
    "SPU": 60,
    "PMO": 58,
    "AYT": 62,
    "LIS": 80,
    "PAR": 120,
}

MONTH_MULTIPLIERS = {
    "june": 1.10,
    "july": 1.30,
    "august": 1.35,
    "september": 1.00,
    "october": 0.90,
    "november": 0.85,
    "december": 1.15,
}


def get_mock_hotel_estimate(
    destination_iata: str,
    duration_days: int,
    month: str | None = None,
    currency: str = "EUR",
) -> HotelEstimate:
    """Return a deterministic hotel estimate without calling an external API."""
    normalized_destination = destination_iata.strip().upper()
    price_per_night = BASE_PRICES.get(normalized_destination, 75)
    nights = max(duration_days - 1, 1)
    month_multiplier = MONTH_MULTIPLIERS.get(
        month.strip().casefold() if month else "", 1.0
    )
    total_price = round(price_per_night * month_multiplier * nights)

    return HotelEstimate(
        destination_iata=normalized_destination,
        price_per_night=price_per_night,
        nights=nights,
        total_price=total_price,
        currency=currency,
        hotel_quality=_hotel_quality(price_per_night),
    )


def _hotel_quality(price_per_night: int) -> str:
    if price_per_night <= 60:
        return "budget"
    if price_per_night <= 90:
        return "mid-range"
    return "premium"
