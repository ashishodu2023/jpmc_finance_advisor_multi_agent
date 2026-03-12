from crewai.tools import BaseTool
import feedparser


class MarketNewsTool(BaseTool):
    name: str = "Market News Tool"
    description: str = "Fetch latest financial market news"

    def _run(self, query: str) -> str:

        feed = feedparser.parse("https://finance.yahoo.com/news/rssindex")

        news = []

        for entry in feed.entries[:5]:
            news.append(entry.title)

        return "\n".join(news)