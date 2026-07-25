from app.data.destinations import DESTINATIONS
from app.schemas.destination import (
    Destination,
    DestinationSearchRequest,
    ScoredDestination,
)


COST_BUDGETS = {"low": 700, "medium": 1_200, "high": 2_000}


def search_destinations(request: DestinationSearchRequest) -> list[ScoredDestination]:
    """Rank the static destination catalog against a search request."""
    ranked = [_score_destination(Destination(**destination), request) for destination in DESTINATIONS]
    ranked.sort(key=lambda destination: (-destination.match_score, destination.city))
    return ranked[: request.limit]


def _score_destination(
    destination: Destination, request: DestinationSearchRequest
) -> ScoredDestination:
    score = 0
    reasons: list[str] = []
    tags = {tag.casefold() for tag in destination.tags}
    preference = request.preferences

    if preference.trip_type and preference.trip_type.casefold() in tags:
        score += 35
        reasons.append(f"Matches your {preference.trip_type} trip preference")

    if preference.climate and preference.climate.casefold() in tags:
        score += 25
        reasons.append(f"Matches your {preference.climate} climate preference")

    if request.month and request.month.casefold() in {
        month.casefold() for month in destination.best_months
    }:
        score += 25
        reasons.append(f"Good for travel in {request.month}")

    if request.budget is not None:
        budget_limit = COST_BUDGETS[destination.cost_level]
        if request.budget >= budget_limit:
            score += 15
            reasons.append(f"{destination.cost_level.capitalize()} cost level fits your budget")
        elif request.budget >= budget_limit * 0.7:
            score += 8
            reasons.append(f"{destination.cost_level.capitalize()} cost level is close to your budget")

    return ScoredDestination(
        **destination.model_dump(),
        match_score=score,
        match_reasons=reasons,
    )
