from fastapi import APIRouter

from app.schemas.destination import DestinationSearchPreferences, DestinationSearchRequest
from app.schemas.travel import (
    ParsedTravelRequest,
    TravelPlanRequest,
    TravelPlanDestination,
    TravelPlanResponse,
    TravelRequestCreate,
)
from app.services.budget_service import calculate_budget_analysis
from app.services.destination_service import search_destinations
from app.services.flight_service import get_mock_flight_estimate
from app.services.hotel_service import get_mock_hotel_estimate
from app.services.recommendation_service import generate_recommendation
from app.services.scoring_service import score_destination
from app.services.travel_parser import parse_travel_request
from app.services.weather_service import get_mock_weather_estimate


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

    currency = parsed_request.currency or "EUR"
    candidate_destinations: list[TravelPlanDestination] = []

    for destination in search_destinations(search_request):
        flight_estimate = get_mock_flight_estimate(
            origin_city=parsed_request.origin,
            destination_iata=destination.iata_code,
            month=parsed_request.month,
            duration_days=parsed_request.duration_days,
            currency=currency,
        )
        hotel_estimate = get_mock_hotel_estimate(
            destination_iata=destination.iata_code,
            duration_days=parsed_request.duration_days,
            month=parsed_request.month,
            currency=currency,
        )
        weather_estimate = (
            get_mock_weather_estimate(
                destination_iata=destination.iata_code,
                month=parsed_request.month,
            )
            if parsed_request.month
            else None
        )

        budget_analysis = (
            calculate_budget_analysis(
                flight_estimate=flight_estimate,
                hotel_estimate=hotel_estimate,
                cost_level=destination.cost_level,
                duration_days=parsed_request.duration_days,
                user_budget=parsed_request.budget,
            )
            if parsed_request.budget and parsed_request.duration_days
            else None
        )

        score_breakdown = (
            score_destination(
                budget_analysis=budget_analysis,
                flight_estimate=flight_estimate,
                hotel_estimate=hotel_estimate,
                weather_estimate=weather_estimate,
                match_score=destination.match_score,
            )
            if budget_analysis
            else None
        )

        candidate_destinations.append(
            TravelPlanDestination(
                **destination.model_dump(),
                flight_estimate=flight_estimate,
                hotel_estimate=hotel_estimate,
                weather_estimate=weather_estimate,
                budget_analysis=budget_analysis,
                score_breakdown=score_breakdown,
            )
        )

    recommendation = generate_recommendation(candidate_destinations)

    return TravelPlanResponse(
        parsed_request=parsed_request,
        candidate_destinations=candidate_destinations,
        next_action="show_candidate_destinations",
        recommendation=recommendation,
    )
