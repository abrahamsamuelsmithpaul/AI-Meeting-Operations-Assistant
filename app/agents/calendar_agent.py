from app.agents.base_agent import BaseAgent
from app.models.meeting_models import CalendarEvents


class CalendarAgent(BaseAgent):

    def __init__(self):
        super().__init__("calendar_event.txt")

    def create_events(self, action_items):

        prompt = self.build_prompt(
            action_items=action_items.model_dump_json(indent=2)
        )

        data = self.ask_json(prompt)

        return CalendarEvents(**data)