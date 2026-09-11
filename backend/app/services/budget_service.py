from app.schemas.budget import BudgetAnalysis
from app.schemas.flight import FlightEstimate
from app.schemas.hotel import HotelEstimate

# Estimated daily local spending (food, transport, activities) by destination cost level
LOCAL_SPENDING_PER_DAY: dict[str, int] = {
    "low": 15,
    "medium": 25,
    "high": 40,
}


def calculate_budget_analysis(
    flight_estimate: FlightEstimate,
    hotel_estimate: HotelEstimate,
    cost_level: str,
    duration_days: int,
    user_budget: int,
) -> BudgetAnalysis:
    daily_local = LOCAL_SPENDING_PER_DAY.get(cost_level, 20)
    local_spending = daily_local * duration_days
    total_cost = flight_estimate.price + hotel_estimate.total_price + local_spending
    budget_remaining = user_budget - total_cost

    return BudgetAnalysis(
        flight_cost=flight_estimate.price,
        hotel_cost=hotel_estimate.total_price,
        local_spending=local_spending,
        total_cost=total_cost,
        budget=user_budget,
        budget_remaining=budget_remaining,
        fits_budget=budget_remaining >= 0,
    )
