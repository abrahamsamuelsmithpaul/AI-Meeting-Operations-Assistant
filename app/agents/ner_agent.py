import spacy

from app.agents.base_agent import BaseAgent
from app.models.meeting_models import NamedEntities
from pathlib import Path
from app.services.ollama_service import OllamaService

class NERAgent(BaseAgent):

    def __init__(self):

        super().__init__("ner_entities.txt")

        self.nlp = spacy.load("en_core_web_sm")

    def extract(self, transcript: str) -> NamedEntities:

        doc = self.nlp(transcript)

        people = sorted(
            list(
                {
                    ent.text
                    for ent in doc.ents
                    if ent.label_ == "PERSON"
                }
            )
        )

        organizations = sorted(
            list(
                {
                    ent.text
                    for ent in doc.ents
                    if ent.label_ == "ORG"
                }
            )
        )

        dates = sorted(
            list(
                {
                    ent.text
                    for ent in doc.ents
                    if ent.label_ == "DATE"
                }
            )
        )

        times = sorted(
            list(
                {
                    ent.text
                    for ent in doc.ents
                    if ent.label_ == "TIME"
                }
            )
        )

        prompt = self.build_prompt(
            transcript=transcript
        )

        llm_entities = self.ask_json(prompt)

        def normalize_strings(value):
            if isinstance(value, list):
                return [
                    item.get("name") if isinstance(item, dict) and "name" in item else str(item)
                    for item in value
                    if item is not None
                ]
            return []

        def normalize_tickets(value):
            if isinstance(value, list):
                return [
                    item.get("id") if isinstance(item, dict) and "id" in item else str(item)
                    for item in value
                    if item is not None
                ]
            return []

        return NamedEntities(
            people=people,
            organizations=organizations,
            dates=dates,
            times=times,
            projects=normalize_strings(llm_entities.get("projects", [])),
            applications=normalize_strings(llm_entities.get("applications", [])),
            tickets=normalize_tickets(llm_entities.get("tickets", [])),
            topics=normalize_strings(llm_entities.get("topics", []))
        )