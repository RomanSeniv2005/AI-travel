from fastapi import APIRouter

from app.schemas.destination import DestinationSearchPreferences, DestinationSearchRequest
from app.schemas.travel import (
    ParsedTravelRequest,
    TravelPlanRequest,
    TravelPlanDestination,
    TravelPlanResponse,
    TravelRequestCreate,
)
from app.services.destination_service import search_destinations
from app.services.flight_service import get_mock_flight_estimate
from app.services.hotel_service import get_mock_hotel_estimate
from app.services.weather_service import get_mock_weather_estimate
from app.services.travel_parser import parse_travel_request


router = APIRouter(prefix="/api/travel", tags=["travel"])


@router.post("/request", response_model=ParsedTravelRequest)
def create_travel_request(payload: TravelRequestCreate):
    return parse_travel_request(payload.message)


@router.post("/plan", response_model=TravelPlanResponse)
def create_travel_plan(payload: TravelPlanRequest):
    parsed_request = parse_travel_request(payload.message)

    if parsed_request.missing_fields:
        return TravelPlanResponse(
            parsed_request=parsed_request,
            candidate_destinations=[],
            next_action="ask_clarification",
        )

    search_request = DestinationSearchRequest(
        month=parsed_request.month,
        budget=parsed_request.budget,
        preferences=DestinationSearchPreferences(
            climate=parsed_request.preferences.climate,
            trip_type=parsed_request.preferences.trip_type,
        ),
    )

    candidate_destinations = [
        TravelPlanDestination(
            **destination.model_dump(),
            flight_estimate=get_mock_flight_estimate(
                origin_city=parsed_request.origin,
                destination_iata=destination.iata_code,
                month=parsed_request.month,
                duration_days=parsed_request.duration_days,
                currency=parsed_request.currency or "EUR",
            ),
            hotel_estimate=get_mock_hotel_estimate(
                destination_iata=destination.iata_code,
                duration_days=parsed_request.duration_days,
                month=parsed_request.month,
                currency=parsed_request.currency or "EUR",
            ),
            weather_estimate=get_mock_weather_estimate(
                destination_iata=destination.iata_code,
                month=parsed_request.month,
            ) if parsed_request.month else None,
        )
        for destination in search_destinations(search_request)
    ]

    return TravelPlanResponse(
        parsed_request=parsed_request,
        candidate_destinations=candidate_destinations,
        next_action="show_candidate_destinations",
    )
