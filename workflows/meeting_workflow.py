"""
Meeting Workflow

Coordinates all AI agents.
"""

from app.agents.meeting_classifier_agent import MeetingClassifierAgent
from app.agents.summary_agent import SummaryAgent
from app.agents.action_item_agent import ActionItemAgent

from app.models.meeting_models import MeetingWorkflowResult


class MeetingWorkflow:

    def __init__(self):

        self.classifier = MeetingClassifierAgent()
        self.summary_agent = SummaryAgent()
        self.action_agent = ActionItemAgent()

    def execute(self, transcript: str) -> MeetingWorkflowResult:

        classification = self.classifier.classify(transcript)

        summary = self.summary_agent.summarize(transcript)

        action_items = self.action_agent.extract(transcript)

        return MeetingWorkflowResult(
            meeting_type=classification,
            summary=summary,
            action_items=action_items
        )