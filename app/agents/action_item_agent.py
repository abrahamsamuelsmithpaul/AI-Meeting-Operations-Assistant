from app.agents.base_agent import BaseAgent
from app.models.meeting_models import ActionItems


class ActionItemAgent(BaseAgent):

    def __init__(self):

        super().__init__("action_items.txt")

    def extract(
        self,
        transcript: str
    ) -> ActionItems:

        prompt = self.build_prompt(
            transcript=transcript
        )

        data = self.ask_json(prompt)
        if not data:
            data = {"action_items": []}
        if "action_items" not in data:
            data = {"action_items": []}

        return ActionItems(**data)