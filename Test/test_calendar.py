import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.agents.action_item_agent import ActionItemAgent
from app.agents.calendar_agent import CalendarAgent

transcript = (
    PROJECT_ROOT
    / "data"
    / "transcripts"
    / "daily_scrum.txt"
).read_text(encoding="utf-8")

action_agent = ActionItemAgent()

actions = action_agent.extract(transcript)

calendar = CalendarAgent()

events = calendar.create_events(actions)

print(events.model_dump_json(indent=4))
