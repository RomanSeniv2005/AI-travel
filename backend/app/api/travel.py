from fastapi import APIRouter

from app.schemas.travel import ParsedTravelRequest, TravelRequestCreate
from app.services.travel_parser import parse_travel_request


router = APIRouter(prefix="/api/travel", tags=["travel"])


@router.post("/request", response_model=ParsedTravelRequest)
def create_travel_request(payload: TravelRequestCreate):
    return parse_travel_request(payload.message)