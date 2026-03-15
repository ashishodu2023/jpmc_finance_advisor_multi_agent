"""Structured output models for investment recommendations."""
from __future__ import annotations

import json
import re
from typing import Any, Dict, Optional

from pydantic import BaseModel, Field


class InvestmentRecommendation(BaseModel):
    """Validated investment recommendation produced by the Advisor."""

    client_age: int = Field(..., ge=18, le=120, description="Client age in years")
    risk_level: str = Field(..., min_length=1, description="e.g. conservative, moderate, aggressive")
    portfolio_allocation: Dict[str, float] = Field(
        ...,
        description="Asset class or category to allocation percentage (e.g. {'equities': 60.0, 'bonds': 40.0})",
    )
    reasoning: str = Field(..., min_length=1, description="Short justification for the recommendation")

    def to_display(self) -> str:
        """Human-readable summary."""
        alloc = ", ".join(f"{k}: {v}%" for k, v in self.portfolio_allocation.items())
        return (
            f"Age: {self.client_age} | Risk: {self.risk_level}\n"
            f"Allocation: {alloc}\n"
            f"Reasoning: {self.reasoning}"
        )


def parse_recommendation_from_text(text: str) -> Optional[InvestmentRecommendation]:
    """
    Try to extract and validate an InvestmentRecommendation from crew output text.
    Looks for a JSON-like block with client_age, risk_level, portfolio_allocation, reasoning.
    """
    if not text or not isinstance(text, str):
        return None
    # Try to find a JSON object in the text
    text = text.strip()
    # First try parsing the whole string
    try:
        data = json.loads(text)
        if isinstance(data, dict):
            return InvestmentRecommendation.model_validate(data)
    except Exception:
        pass
    # Look for ```json ... ``` or {...}
    for pattern in (r"```(?:json)?\s*(\{[\s\S]*?\})\s*```", r"(\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\})"):
        for m in re.finditer(pattern, text):
            try:
                raw = m.group(1).strip()
                data = json.loads(raw)
                if isinstance(data, dict) and "portfolio_allocation" in data:
                    return InvestmentRecommendation.model_validate(data)
            except Exception:
                continue
    return None
