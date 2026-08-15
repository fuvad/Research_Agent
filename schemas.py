from pydantic import BaseModel


class Competitor(BaseModel):
    name: str
    key_features: list[str]
    unit_price_per_month: float
    calculated_total_cost: float


class Comparison(BaseModel):
    competitors: list[Competitor]
    recommendation: str
    reasoning_explanation: str