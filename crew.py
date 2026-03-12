from crewai import Agent, Crew, Task, Process
from crewai.project import CrewBase, agent, task, crew

from tools.internet_tools import internet_tool
from tools.knowledge_tools import FinancialKnowledgeTool
from tools.yahoo_finance_tool import YahooFinanceTool
from tools.market_news_tool import MarketNewsTool
from tools.risk_assessment_tool import RiskAssessmentTool

@CrewBase
class InvestmentCrew():

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    # -------- Agents --------

    @agent
    def client(self) -> Agent:
        return Agent(
            config=self.agents_config["client_agent"],
            verbose=True
        )

    @agent
    def advisor(self) -> Agent:
        return Agent(
            config=self.agents_config["advisor_agent"],
            verbose=True
        )

    @agent
    def analyst(self) -> Agent:
        return Agent(
        config=self.agents_config["analyst_agent"],
        tools=[
            internet_tool,
            FinancialKnowledgeTool(),
            YahooFinanceTool(),
            MarketNewsTool(),
            RiskAssessmentTool()
        ],
        verbose=True
    )

    # -------- Tasks --------

    @task
    def generate_client_profile(self) -> Task:
        return Task(
            config=self.tasks_config["generate_client_profile"]
        )

    @task
    def advisor_planning(self) -> Task:
        return Task(
            config=self.tasks_config["advisor_planning"]
        )

    @task
    def research_investments(self) -> Task:
        return Task(
            config=self.tasks_config["research_investments"]
        )

    @task
    def provide_advice(self) -> Task:
        return Task(
            config=self.tasks_config["provide_advice"]
        )

    # -------- Crew --------

    @crew
    def crew(self) -> Crew:
        return Crew(
        agents=[
            self.client(),
            self.analyst()
        ],
        tasks=self.tasks,
        manager_agent=self.advisor(),
        process=Process.hierarchical,
        verbose=True
    )   