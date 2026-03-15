"""Yahoo Finance tool for real-world market data (Analyst agent)."""
from __future__ import annotations

from crewai.tools import BaseTool
import yfinance as yf


# Fields useful for investment research
PRICE_FIELDS = ("currentPrice", "previousClose", "open", "regularMarketPrice")
INFO_FIELDS = (
    "shortName", "sector", "industry", "marketCap", "trailingPE",
    "forwardPE", "dividendYield", "fiftyTwoWeekHigh", "fiftyTwoWeekLow",
    "averageVolume", "volume",
)


def _format_number(val: float | None) -> str:
    if val is None:
        return "N/A"
    if isinstance(val, (int, float)) and val >= 1e9:
        return f"{val / 1e9:.2f}B"
    if isinstance(val, (int, float)) and val >= 1e6:
        return f"{val / 1e6:.2f}M"
    if isinstance(val, (int, float)) and val >= 1e3:
        return f"{val / 1e3:.2f}K"
    return str(val) if val is not None else "N/A"


class YahooFinanceTool(BaseTool):
    """Fetch real-time stock and ETF data for ticker symbols."""

    name: str = "Yahoo Finance Tool"
    description: str = (
        "Fetch market data for a ticker (e.g. AAPL, MSFT, SPY, QQQ). "
        "Returns price, sector, market cap, P/E, 52-week range, and volume. "
        "Use for research when the advisor requests specific symbols or asset classes."
    )

    def _run(self, ticker: str) -> str:
        if not ticker or not str(ticker).strip():
            return "Error: ticker symbol is required (e.g. AAPL, SPY)."
        ticker = str(ticker).strip().upper()
        try:
            stock = yf.Ticker(ticker)
            info = stock.info
            if not info:
                return f"No data found for ticker: {ticker}"
            parts = [f"Ticker: {ticker}"]
            name = info.get("shortName") or info.get("longName")
            if name:
                parts.append(f"Name: {name}")
            for f in PRICE_FIELDS:
                v = info.get(f)
                if v is not None:
                    parts.append(f"{f}: {v}")
            if info.get("sector"):
                parts.append(f"Sector: {info.get('sector')}")
            if info.get("industry"):
                parts.append(f"Industry: {info.get('industry')}")
            mc = info.get("marketCap")
            if mc is not None:
                parts.append(f"Market cap: {_format_number(mc)}")
            pe = info.get("trailingPE") or info.get("forwardPE")
            if pe is not None:
                parts.append(f"P/E: {pe}")
            div = info.get("dividendYield")
            if div is not None and div != 0:
                parts.append(f"Dividend yield: {div:.2%}" if isinstance(div, (int, float)) else f"Dividend yield: {div}")
            high = info.get("fiftyTwoWeekHigh")
            low = info.get("fiftyTwoWeekLow")
            if high is not None or low is not None:
                parts.append(f"52w range: {_format_number(low)} - {_format_number(high)}")
            vol = info.get("volume") or info.get("averageVolume")
            if vol is not None:
                parts.append(f"Volume: {_format_number(vol)}")
            return "\n".join(parts)
        except Exception as e:
            return f"Error fetching {ticker}: {e!s}"
