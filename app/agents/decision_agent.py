from app.agents.base_agent import BaseAgent
from app.models.meeting_models import Decisions


class DecisionAgent(BaseAgent):

    def __init__(self):
        super().__init__("decisions.txt")

    def extract(self, transcript: str) -> Decisions:

        prompt = self.build_prompt(
            transcript=transcript
        )

        data = self.ask_json(prompt)
        if not data:
            data = {"decisions": []}
        if "decisions" not in data:
            data = {"decisions": []}

        return Decisions(**data)