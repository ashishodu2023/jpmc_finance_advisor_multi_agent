from crewai.tools import BaseTool

class FinancialKnowledgeTool(BaseTool):
    name: str = "Financial Knowledge Base"
    description: str = "Provides financial investment knowledge."

    def _run(self, query: str) -> str:
        knowledge = {
            "portfolio diversification": "Diversification reduces portfolio risk.",
            "etf": "ETFs track market indexes and provide diversification.",
            "bonds": "Bonds are fixed income securities with lower volatility."
        }

        return knowledge.get(query.lower(), "No information available.")