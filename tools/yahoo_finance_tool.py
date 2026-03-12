from crewai.tools import BaseTool
import yfinance as yf


class YahooFinanceTool(BaseTool):
    name: str = "Yahoo Finance Tool"
    description: str = "Fetch stock market data."

    def _run(self, ticker: str) -> str:
        stock = yf.Ticker(ticker)
        info = stock.info

        price = info.get("currentPrice", "N/A")
        market_cap = info.get("marketCap", "N/A")

        return f"{ticker} price: {price}, market cap: {market_cap}"