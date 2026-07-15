from app.agents.action_item_agent import ActionItemAgent
from app.agents.decision_agent import DecisionAgent
from app.agents.meeting_classifier_agent import MeetingClassifierAgent
from app.agents.summary_agent import SummaryAgent
from app.agents.ner_agent import NERAgent
from app.agents.risk_agent import RiskAgent
from app.agents.calendar_agent import CalendarAgent
from app.models.meeting_models import MeetingWorkflowResult


class MeetingWorkflow:
    def __init__(self):
        self.classifier = MeetingClassifierAgent()
        self.summarizer = SummaryAgent()
        self.action_item_agent = ActionItemAgent()
        self.decision_agent = DecisionAgent()
        self.ner_agent = NERAgent()
        self.risk_agent = RiskAgent()
        self.calendar_agent = CalendarAgent()

    def execute(self, transcript: str) -> MeetingWorkflowResult:
        classification = self.classifier.classify(transcript)
        summary = self.summarizer.summarize(transcript)
        action_items = self.action_item_agent.extract(transcript)
        decisions = self.decision_agent.extract(transcript)
        entities = self.ner_agent.extract(transcript)
        risks = self.risk_agent.extract(transcript)
        calendar_events = self.calendar_agent.create_events(action_items)

        return MeetingWorkflowResult(
            meeting_type=classification,
            summary=summary,
            action_items=action_items,
            decisions=decisions,
            risks=risks,
            entities=entities,
            calendar_events=calendar_events
        )
