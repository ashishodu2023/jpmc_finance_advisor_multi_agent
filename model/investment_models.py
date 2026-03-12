from pydantic import BaseModel
from typing import List, Optional,Dict


class InvestmentRecommendation(BaseModel):
    client_age: int
    risk_level: str
    portfolio_allocation: Dict[str, float]
    reasoning: str