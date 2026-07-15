import json

from app.agents.base_agent import BaseAgent
from app.models.meeting_models import MeetingSummary


class SummaryAgent(BaseAgent):

    def __init__(self):
        super().__init__("meeting_summary.txt")

    def summarize(self, transcript: str) -> MeetingSummary:

        prompt = self.build_prompt(
            transcript=transcript
        )

        response = self.ask_llm(prompt)

        data = json.loads(response)

        return MeetingSummary(**data)