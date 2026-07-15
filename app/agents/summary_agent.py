from app.models.meeting_models import MeetingSummary

from .base_agent import BaseAgent


class SummaryAgent(BaseAgent):

    def __init__(self):

        super().__init__("meeting_summary.txt")

    def summarize(self, transcript):

        prompt = self.build_prompt(
            transcript=transcript
        )

        data = self.ask_json(prompt)
        if not data:
            data = {
                "meeting_objective": "Unavailable",
                "executive_summary": "Unavailable",
                "technical_summary": "Unavailable",
                "business_summary": "Unavailable",
                "overall_sentiment": "Neutral",
            }
        if not all(key in data for key in ["meeting_objective", "executive_summary", "technical_summary", "business_summary", "overall_sentiment"]):
            data = {
                "meeting_objective": data.get("meeting_objective", "Unavailable"),
                "executive_summary": data.get("executive_summary", "Unavailable"),
                "technical_summary": data.get("technical_summary", "Unavailable"),
                "business_summary": data.get("business_summary", "Unavailable"),
                "overall_sentiment": data.get("overall_sentiment", "Neutral"),
            }

        return MeetingSummary(**data)