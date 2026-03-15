"""Market news tool for the Analyst agent."""
from __future__ import annotations

from crewai.tools import BaseTool
import feedparser

RSS_URL = "https://finance.yahoo.com/news/rssindex"
MAX_ENTRIES = 8


class MarketNewsTool(BaseTool):
    """Fetch latest financial market headlines for context."""

    name: str = "Market News Tool"
    description: str = (
        "Fetch the latest financial market news headlines from Yahoo Finance. "
        "Use when the advisor's research plan asks for recent market context or sentiment."
    )

    def _run(self, query: str = "") -> str:
        try:
            feed = feedparser.parse(RSS_URL)
        except Exception as e:
            return f"Error fetching news: {e!s}"
        entries = getattr(feed, "entries", None) or []
        if not entries:
            return "No news entries available at the moment."
        headlines = []
        for entry in entries[:MAX_ENTRIES]:
            title = getattr(entry, "title", None)
            if title:
                headlines.append(title)
            published = getattr(entry, "published", None)
            if published:
                headlines[-1] = f"- {headlines[-1]} ({published[:10]})"
            else:
                headlines[-1] = f"- {headlines[-1]}"
        return "Latest headlines:\n" + "\n".join(headlines)
