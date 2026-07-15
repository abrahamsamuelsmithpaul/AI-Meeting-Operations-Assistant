import sys
from pathlib import Path

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.agents.decision_agent import DecisionAgent

# Read sample transcript
transcript = (
    PROJECT_ROOT
    / "data"
    / "transcripts"
    / "daily_scrum.txt"
).read_text(encoding="utf-8")

# Initialize the agent
agent = DecisionAgent()

# Extract decisions
result = agent.extract(transcript)

# Print formatted JSON
print(result.model_dump_json(indent=4))