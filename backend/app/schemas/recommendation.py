from pydantic import BaseModel

from app.schemas.budget import BudgetAnalysis, ScoreBreakdown


class RankedDestination(BaseModel):
    city: str
    country: str
    iata_code: str
    total_score: int
    total_cost: int | None
    fits_budget: bool | None


class Recommendation(BaseModel):
    city: str
    country: str
    iata_code: str
    budget_analysis: BudgetAnalysis
    score_breakdown: ScoreBreakdown
    reasons: list[str]
    alternatives: list[RankedDestination]
