from crew import InvestmentCrew
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

crew = InvestmentCrew().crew()
result = crew.kickoff()
print("\nFinal Result:\n")
print(result)