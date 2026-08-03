from fastapi import APIRouter

from app.schemas.flight import FlightEstimate, FlightSearchRequest
from app.services.flight_service import get_mock_flight_estimate


router = APIRouter(prefix="/api/flights", tags=["flights"])


@router.post("/estimate", response_model=FlightEstimate)
def estimate_flight(payload: FlightSearchRequest):
    return get_mock_flight_estimate(
        origin_city=payload.origin_city,
        destination_iata=payload.destination_iata,
        month=payload.month,
        duration_days=payload.duration_days,
        currency=payload.currency,
    )
