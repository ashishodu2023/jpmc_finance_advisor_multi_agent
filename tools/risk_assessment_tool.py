"""Risk assessment helper for the Analyst agent."""
from __future__ import annotations

from crewai.tools import BaseTool


def _assess(age: int, risk_aversion_hint: str | None = None) -> str:
    """Produce a short risk recommendation based on age and optional risk hint."""
    risk_hint = (risk_aversion_hint or "").lower()
    if age < 0 or age > 120:
        return "Invalid age; use a realistic client age."
    if age < 35:
        if "conservative" in risk_hint or "low" in risk_hint:
            return "Young but risk-averse: moderate growth with higher bond allocation (e.g. 40% equity, 60% bonds/cash)."
        return "Young investor with long horizon: high growth portfolio typically appropriate (e.g. 80–90% equity, 10–20% bonds)."
    if age < 50:
        if "conservative" in risk_hint or "low" in risk_hint:
            return "Mid-life, risk-averse: balanced-moderate (e.g. 50% equity, 50% bonds)."
        return "Mid-life: balanced portfolio (e.g. 60–70% equity, 30–40% bonds)."
    if age < 65:
        if "aggressive" in risk_hint or "high" in risk_hint:
            return "Pre-retirement, higher risk tolerance: moderate growth (e.g. 50–60% equity)."
        return "Pre-retirement: conservative-balanced (e.g. 40–50% equity, 50–60% bonds/cash)."
    return "Retirement age: conservative portfolio (e.g. 20–40% equity, 60–80% bonds/cash), focus on income and capital preservation."


class RiskAssessmentTool(BaseTool):
    """Evaluate risk profile suggestions based on client age and optional risk preference."""

    name: str = "Risk Assessment Tool"
    description: str = (
        "Evaluate suggested risk profile given client age (number) and optional risk preference "
        "(e.g. 'conservative', 'moderate', 'aggressive'). Use when the advisor's plan asks for risk-based allocation guidance."
    )

    def _run(self, age: str, risk_aversion: str = "") -> str:
        """Run risk assessment. Pass the client's age from the profile as a string (e.g. '28', '52')."""
        try:
            age_val = int(str(age).strip())
        except (TypeError, ValueError):
            return "Error: age must be a number (e.g. '28' or '52')."
        return _assess(age_val, risk_aversion or None)
