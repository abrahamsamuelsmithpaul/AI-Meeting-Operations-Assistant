import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.agents.action_item_agent import ActionItemAgent

transcript = (
    PROJECT_ROOT
    / "data"
    / "transcripts"
    / "daily_scrum.txt"
).read_text(encoding="utf-8")

agent = ActionItemAgent()

result = agent.extract(transcript)

print(result.model_dump_json(indent=4))