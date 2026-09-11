from pydantic import BaseModel


class BudgetAnalysis(BaseModel):
    flight_cost: int
    hotel_cost: int
    local_spending: int
    total_cost: int
    budget: int
    budget_remaining: int
    fits_budget: bool


class ScoreBreakdown(BaseModel):
    budget_fit: int
    weather: int
    flight: int
    hotel: int
    preference: int
    total: int
