"""Tests for investment recommendation model and parsing."""
from __future__ import annotations

import sys
from pathlib import Path

_root = Path(__file__).resolve().parent.parent
if str(_root) not in sys.path:
    sys.path.insert(0, str(_root))

from model.investment_models import (
    InvestmentRecommendation,
    parse_recommendation_from_text,
)


def test_recommendation_valid():
    rec = InvestmentRecommendation(
        client_age=45,
        risk_level="moderate",
        portfolio_allocation={"equities": 60.0, "bonds": 35.0, "cash": 5.0},
        reasoning="Balanced for mid-life with moderate risk tolerance.",
    )
    assert rec.client_age == 45
    assert rec.risk_level == "moderate"
    assert sum(rec.portfolio_allocation.values()) == 100.0
    assert "Balanced" in rec.reasoning


def test_recommendation_to_display():
    rec = InvestmentRecommendation(
        client_age=30,
        risk_level="aggressive",
        portfolio_allocation={"equities": 90.0, "bonds": 10.0},
        reasoning="Long horizon.",
    )
    out = rec.to_display()
    assert "30" in out
    assert "aggressive" in out
    assert "equities" in out.lower()


def test_parse_from_json_string():
    raw = '{"client_age": 50, "risk_level": "moderate", "portfolio_allocation": {"equities": 50, "bonds": 50}, "reasoning": "Test."}'
    rec = parse_recommendation_from_text(raw)
    assert rec is not None
    assert rec.client_age == 50
    assert rec.portfolio_allocation["equities"] == 50


def test_parse_from_text_with_json_block():
    text = "Here is the recommendation:\n```json\n{\"client_age\": 35, \"risk_level\": \"aggressive\", \"portfolio_allocation\": {\"equities\": 80, \"bonds\": 20}, \"reasoning\": \"Young investor.\"}\n```"
    rec = parse_recommendation_from_text(text)
    assert rec is not None
    assert rec.client_age == 35


def test_parse_invalid_returns_none():
    assert parse_recommendation_from_text("") is None
    assert parse_recommendation_from_text("no json here") is None
