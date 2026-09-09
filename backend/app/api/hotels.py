from fastapi import APIRouter

from app.schemas.hotel import HotelEstimate, HotelSearchRequest
from app.services.hotel_service import get_mock_hotel_estimate


router = APIRouter(prefix="/api/hotels", tags=["hotels"])


@router.post("/estimate", response_model=HotelEstimate)
def estimate_hotel(payload: HotelSearchRequest):
    return get_mock_hotel_estimate(
        destination_iata=payload.destination_iata,
        duration_days=payload.duration_days,
        month=payload.month,
        currency=payload.currency,
    )
