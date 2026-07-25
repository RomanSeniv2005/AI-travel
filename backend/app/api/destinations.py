from fastapi import APIRouter

from app.schemas.destination import DestinationSearchRequest, ScoredDestination
from app.services.destination_service import search_destinations


router = APIRouter(prefix="/api/destinations", tags=["destinations"])


@router.post("/search", response_model=list[ScoredDestination])
def search_destination_candidates(payload: DestinationSearchRequest):
    return search_destinations(payload)
