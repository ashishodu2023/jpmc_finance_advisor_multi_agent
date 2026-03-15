"""Unit tests for analyst tools."""
from __future__ import annotations

import pytest

# Add project root to path when running tests
import sys
from pathlib import Path
_root = Path(__file__).resolve().parent.parent
if str(_root) not in sys.path:
    sys.path.insert(0, str(_root))

from tools.knowledge_tools import FinancialKnowledgeTool, _best_match, _normalize_query
from tools.risk_assessment_tool import RiskAssessmentTool, _assess
from tools.yahoo_finance_tool import YahooFinanceTool


class TestFinancialKnowledgeTool:
    def test_query_returns_content(self):
        tool = FinancialKnowledgeTool()
        out = tool._run("diversification")
        assert "diversification" in out.lower() or "risk" in out.lower()
        assert "No information available" not in out or "diversification" in out.lower()

    def test_empty_query(self):
        tool = FinancialKnowledgeTool()
        assert "topic" in tool._run("").lower() or "provide" in tool._run("").lower()

    def test_unknown_topic(self):
        tool = FinancialKnowledgeTool()
        out = tool._run("xyznonexistent123")
        assert "No information" in out or "Try:" in out

    def test_normalize_query(self):
        assert _normalize_query("  ETF  ") == "etf"
        assert _normalize_query("Asset Allocation") == "asset allocation"

    def test_best_match_exact(self):
        key, val = _best_match("etf")
        assert key == "etf"
        assert "ETF" in val or "exchange" in val.lower()


class TestRiskAssessmentTool:
    def test_young_high_growth(self):
        out = _assess(30, None)
        assert "equity" in out.lower() or "growth" in out.lower()

    def test_pre_retirement(self):
        out = _assess(60, None)
        assert "conservative" in out.lower() or "bond" in out.lower() or "income" in out.lower()

    def test_tool_accepts_string_age(self):
        tool = RiskAssessmentTool()
        out = tool._run("45")
        assert "balanced" in out.lower() or "equity" in out.lower() or "bond" in out.lower()

    def test_tool_invalid_age(self):
        tool = RiskAssessmentTool()
        out = tool._run("not a number")
        assert "Error" in out or "number" in out.lower()


class TestYahooFinanceTool:
    def test_missing_ticker(self):
        tool = YahooFinanceTool()
        out = tool._run("")
        assert "required" in out.lower() or "ticker" in out.lower()

    def test_valid_ticker_returns_data(self):
        tool = YahooFinanceTool()
        out = tool._run("AAPL")
        assert "AAPL" in out
        assert "Error" not in out or "N/A" in out  # may have N/A for some fields
