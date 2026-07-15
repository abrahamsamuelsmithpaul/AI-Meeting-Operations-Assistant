import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

try:
    import importlib
    MeetingWorkflow = importlib.import_module("app.workflows.meeting_workflow").MeetingWorkflow
except Exception:
    # Fallback: load module directly by path if package import cannot be resolved
    import importlib.util

    module_path = PROJECT_ROOT / "app" / "workflows" / "meeting_workflow.py"
    spec = importlib.util.spec_from_file_location("app.workflows.meeting_workflow", str(module_path))
    # Ensure spec and loader are available before creating the module
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load module from {module_path}")
    meeting_workflow = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(meeting_workflow)
    MeetingWorkflow = meeting_workflow.MeetingWorkflow

transcript = (
    PROJECT_ROOT
    / "data"
    / "transcripts"
    / "daily_scrum.txt"
).read_text(encoding="utf-8")

workflow = MeetingWorkflow()

result = workflow.execute(transcript)

print(result.model_dump_json(indent=4))