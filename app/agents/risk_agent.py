from app.agents.base_agent import BaseAgent
from app.models.meeting_models import Risks


class RiskAgent(BaseAgent):

    def __init__(self):
        super().__init__("risks.txt")

    def extract(self, transcript: str) -> Risks:

        prompt = self.build_prompt(
            transcript=transcript
        )

        data = self.ask_json(prompt)
        if not isinstance(data, dict):
            data = {}

        risks = data.get("risks")
        if not isinstance(risks, list):
            data = {"risks": []}

        return Risks(**data)

    def analyze(self, transcript: str) -> Risks:
        """Alias for extract() for backward compatibility."""
        return self.extract(transcript)
