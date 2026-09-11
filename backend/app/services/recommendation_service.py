from app.schemas.recommendation import RankedDestination, Recommendation
from app.schemas.travel import TravelPlanDestination


def generate_recommendation(
    destinations: list[TravelPlanDestination],
) -> Recommendation | None:
    scored = [d for d in destinations if d.score_breakdown is not None and d.budget_analysis is not None]
    if not scored:
        return None

    ranked = sorted(scored, key=lambda d: d.score_breakdown.total, reverse=True)
    best = ranked[0]

    return Recommendation(
        city=best.city,
        country=best.country,
        iata_code=best.iata_code,
        budget_analysis=best.budget_analysis,
        score_breakdown=best.score_breakdown,
        reasons=_build_reasons(best),
        alternatives=[
            RankedDestination(
                city=d.city,
                country=d.country,
                iata_code=d.iata_code,
                total_score=d.score_breakdown.total,
                total_cost=d.budget_analysis.total_cost,
                fits_budget=d.budget_analysis.fits_budget,
            )
            for d in ranked[1:]
        ],
    )


def _build_reasons(dest: TravelPlanDestination) -> list[str]:
    reasons: list[str] = []

    if dest.budget_analysis:
        ba = dest.budget_analysis
        if ba.fits_budget:
            reasons.append(f"Fits your budget — €{ba.budget_remaining} remaining")
        else:
            reasons.append(f"Slightly over budget by €{abs(ba.budget_remaining)}")

    if dest.weather_estimate:
        we = dest.weather_estimate
        reasons.append(f"{we.avg_temperature_c}°C average temperature in {we.month}")
        reasons.append(f"{we.rain_risk.capitalize()} rain risk")

    if dest.flight_estimate:
        fe = dest.flight_estimate
        flight_type = "direct" if fe.stops == 0 else f"{fe.stops} stop"
        reasons.append(f"Flight €{fe.price} ({flight_type}, {fe.airline})")

    if dest.hotel_estimate:
        he = dest.hotel_estimate
        reasons.append(f"Hotel €{he.total_price} for {he.nights} nights ({he.hotel_quality})")

    if dest.match_score >= 80:
        reasons.append("Strong match for your travel preferences")
    elif dest.match_score >= 60:
        reasons.append("Good match for your travel preferences")

    return reasons
