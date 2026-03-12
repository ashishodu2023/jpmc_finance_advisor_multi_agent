from crewai.tools import BaseTool


class RiskAssessmentTool(BaseTool):
    name: str = "Risk Assessment Tool"
    description: str = "Evaluate client risk tolerance."

    def _run(self, age: int) -> str:

        if age < 35:
            return "High growth portfolio recommended"
        elif age < 55:
            return "Balanced portfolio recommended"
        else:
            return "Conservative portfolio recommended"