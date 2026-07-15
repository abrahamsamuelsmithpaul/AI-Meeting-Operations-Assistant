import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.services.ollama_service import OllamaService

service = OllamaService()

response = service.generate(
    "Explain what a Daily Scrum meeting is in 3 lines."
)

print(response)