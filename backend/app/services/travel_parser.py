import re

from app.schemas.travel import ParsedTravelRequest, TravelPreferences


MONTHS = [
    "january", "february", "march", "april", "may", "june",
    "july", "august", "september", "october", "november", "december",
]


def parse_travel_request(message: str) -> ParsedTravelRequest:
    text = message.lower()

    budget = extract_budget(text)
    currency = extract_currency(text)
    duration_days = extract_duration(text)
    month = extract_month(text)
    origin = extract_origin(message)

    preferences = TravelPreferences(
        climate=extract_climate(text),
        trip_type=extract_trip_type(text),
    )

    missing_fields = []

    if origin is None:
        missing_fields.append("origin")

    if budget is None:
        missing_fields.append("budget")

    if duration_days is None:
        missing_fields.append("duration_days")

    if month is None:
        missing_fields.append("month")

    return ParsedTravelRequest(
        origin=origin,
        budget=budget,
        currency=currency or "EUR",
        duration_days=duration_days,
        month=month,
        preferences=preferences,
        missing_fields=missing_fields,
    )


def extract_budget(text: str) -> int | None:
    patterns = [
        r"€\s?(\d+)",
        r"eur\s?(\d+)",
        r"under\s?€?\s?(\d+)",
        r"budget\s?of\s?€?\s?(\d+)",
    ]

    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return int(match.group(1))

    return None


def extract_currency(text: str) -> str | None:
    if "€" in text or "eur" in text:
        return "EUR"

    if "$" in text or "usd" in text:
        return "USD"

    if "pln" in text or "zł" in text:
        return "PLN"

    return None


def extract_duration(text: str) -> int | None:
    patterns = [
        r"for\s+(\d+)\s+days",
        r"(\d+)\s+days",
        r"for\s+(\d+)\s+day",
        r"(\d+)\s+day",
        r"one\s+week",
        r"1\s+week",
    ]

    for pattern in patterns:
        match = re.search(pattern, text)

        if not match:
            continue

        if "week" in pattern:
            return 7

        return int(match.group(1))

    return None


def extract_month(text: str) -> str | None:
    for month in MONTHS:
        if month in text:
            return month.capitalize()

    return None


def extract_origin(message: str) -> str | None:
    match = re.search(r"from\s+([A-Z][a-zA-Z\s]+)", message)

    if not match:
        return None

    origin = match.group(1).strip()

    stop_words = [" in ", " for ", " under ", " with "]

    for stop_word in stop_words:
        if stop_word in origin.lower():
            origin = origin[: origin.lower().index(stop_word)].strip()

    return origin


def extract_climate(text: str) -> str | None:
    if "warm" in text or "hot" in text or "sunny" in text:
        return "warm"

    if "cold" in text:
        return "cold"

    return None


def extract_trip_type(text: str) -> str | None:
    if "beach" in text:
        return "beach"

    if "city" in text or "city trip" in text:
        return "city"

    if "ski" in text or "snow" in text:
        return "ski"

    return None