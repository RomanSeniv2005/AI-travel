from fastapi import APIRouter

from app.schemas.destination import DestinationSearchPreferences, DestinationSearchRequest
from app.schemas.travel import (
    ParsedTravelRequest,
    TravelPlanRequest,
    TravelPlanResponse,
    TravelRequestCreate,
)
from app.services.destination_service import search_destinations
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

    return TravelPlanResponse(
        parsed_request=parsed_request,
        candidate_destinations=search_destinations(search_request),
        next_action="show_candidate_destinations",
    )
