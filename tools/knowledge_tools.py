"""Financial knowledge store for the Analyst agent."""
from __future__ import annotations

import re

from crewai.tools import BaseTool

# Production-style knowledge base: concepts an analyst would reference
FINANCIAL_KNOWLEDGE: dict[str, str] = {
    "portfolio diversification": (
        "Diversification spreads risk across asset classes, sectors, and geographies. "
        "It reduces unsystematic risk; it does not eliminate market risk. "
        "Recommended: mix of equities, fixed income, and alternatives based on risk tolerance."
    ),
    "asset allocation": (
        "Asset allocation is the mix of stocks, bonds, cash, and alternatives. "
        "It is a major driver of long-term returns. Common frameworks: 60/40 (equity/bond), "
        "age-based (e.g. (100 - age)% in equities), or risk-based tiers (conservative, moderate, aggressive)."
    ),
    "risk tolerance": (
        "Risk tolerance is the client's ability and willingness to accept loss. "
        "Factors: age, time horizon, income stability, and past experience. "
        "Often classified as conservative, moderate, or aggressive for portfolio design."
    ),
    "etf": (
        "ETFs (exchange-traded funds) track indices or sectors, trade like stocks, "
        "and typically have lower fees than mutual funds. They offer diversification "
        "and liquidity. Common uses: broad market exposure (e.g. S&P 500), sector bets, bonds."
    ),
    "bonds": (
        "Bonds are fixed-income securities: issuer pays periodic interest and principal at maturity. "
        "Generally lower volatility than equities; sensitive to interest rates. "
        "Types: government, corporate, municipal; consider duration and credit quality."
    ),
    "index fund": (
        "Index funds replicate a market index (e.g. S&P 500, total market). "
        "Low cost, broad diversification, and typically tax-efficient. "
        "Suitable as core holdings for long-term investors."
    ),
    "dollar cost averaging": (
        "Dollar-cost averaging (DCA) means investing fixed amounts at regular intervals. "
        "It reduces the impact of volatility and removes timing bias. "
        "Useful for building positions over time in volatile markets."
    ),
    "rebalancing": (
        "Rebalancing restores the target asset allocation by selling winners and buying underweight assets. "
        "It enforces discipline and can reduce risk. Typical frequency: annually or when drift exceeds a threshold (e.g. 5%)."
    ),
    "equity": (
        "Equities (stocks) represent ownership in companies. Higher expected return and volatility than bonds. "
        "Suitable for long time horizons and higher risk tolerance. "
        "Can be accessed via individual stocks, ETFs, or mutual funds."
    ),
    "volatility": (
        "Volatility measures price variability (e.g. standard deviation of returns). "
        "Higher volatility implies higher uncertainty and potential drawdowns. "
        "Risk-averse clients may prefer lower-volatility allocations."
    ),
    "inflation": (
        "Inflation erodes purchasing power. Long-term portfolios should include assets that tend to "
        "outpace inflation (e.g. equities, real estate, TIPS). Cash and long-duration bonds can lag."
    ),
    "emergency fund": (
        "An emergency fund is 3–6 months of expenses in liquid, low-risk assets (e.g. savings, money market). "
        "It should be in place before aggressive investing and kept separate from long-term allocation."
    ),
    "tax efficiency": (
        "Tax efficiency: use tax-advantaged accounts (401k, IRA) first; consider placement of bonds in tax-deferred "
        "and equities in taxable; use ETFs for taxable where appropriate; be mindful of turnover and dividends."
    ),
    "sector": (
        "Sectors (e.g. technology, healthcare, financials) allow targeted exposure. "
        "Sector concentration adds risk; diversification across sectors is often recommended for most clients."
    ),
    "market cap": (
        "Market capitalization (large-, mid-, small-cap) reflects company size. "
        "Large-cap: more stable, lower growth potential. Small-cap: higher volatility and growth potential. "
        "Blending caps can improve diversification."
    ),
}


def _normalize_query(q: str) -> str:
    """Normalize for lookup: lowercase, collapse spaces, remove punctuation."""
    if not q or not isinstance(q, str):
        return ""
    s = re.sub(r"[^\w\s]", "", q.lower()).strip()
    return re.sub(r"\s+", " ", s)


def _best_match(query: str) -> tuple[str | None, str]:
    """Return (key, value) for best matching entry or (None, default_message)."""
    norm = _normalize_query(query)
    if not norm:
        return None, "No information available for empty query."
    # Exact match
    if norm in FINANCIAL_KNOWLEDGE:
        return norm, FINANCIAL_KNOWLEDGE[norm]
    # Substring match: key in query or query in key
    for key, value in FINANCIAL_KNOWLEDGE.items():
        key_norm = _normalize_query(key)
        if norm in key_norm or key_norm in norm:
            return key, value
    return None, "No information available for that topic. Try: diversification, asset allocation, ETF, bonds, risk tolerance."


class FinancialKnowledgeTool(BaseTool):
    """Tool that provides structured financial and investment knowledge for the Analyst."""

    name: str = "Financial Knowledge Base"
    description: str = (
        "Look up financial and investment concepts (e.g. portfolio diversification, "
        "asset allocation, risk tolerance, ETF, bonds, index fund, rebalancing, volatility). "
        "Use when the advisor's research plan requires definitions or best practices."
    )

    def _run(self, query: str) -> str:
        if not query or not str(query).strip():
            return "Please provide a topic (e.g. diversification, ETF, bonds)."
        key, value = _best_match(str(query))
        return value
