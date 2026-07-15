from pathlib import Path

from app.models.meeting_models import MeetingClassification
from app.services.ollama_service import OllamaService


class MeetingClassifierAgent:

    def __init__(self):
        self.ollama = OllamaService()

        prompt_file = (
            Path(__file__).resolve().parents[1]
            / "prompts"
            / "classify_meeting.txt"
        )

        self.prompt_template = prompt_file.read_text(encoding="utf-8")

    def classify(self, transcript: str) -> MeetingClassification:

        prompt = self.prompt_template.replace(
            "{transcript}",
            transcript
        )

        data = self.ollama.generate_json(prompt)
        if not data:
            data = {"meeting_type": "Unknown", "confidence": 0.0, "reason": "Ollama unavailable"}

        return MeetingClassification(**data)