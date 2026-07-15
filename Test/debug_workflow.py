import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.workflows.meeting_workflow import MeetingWorkflow

transcript = (
    PROJECT_ROOT
    / "data"
    / "transcripts"
    / "daily_scrum.txt"
).read_text(encoding="utf-8")

workflow = MeetingWorkflow()

print("Testing individual agent calls...")

print("\n1. Testing classifier...")
try:
    classification = workflow.classifier.classify(transcript)
    print(f"✓ Classification: {classification.meeting_type}")
except Exception as e:
    print(f"✗ Error: {e}")

print("\n2. Testing summary agent...")
try:
    summary = workflow.summary_agent.summarize(transcript)
    print(f"✓ Summary extracted")
except Exception as e:
    print(f"✗ Error: {e}")

print("\n3. Testing action item agent...")
try:
    action_items = workflow.action_agent.extract(transcript)
    print(f"✓ Action items: {len(action_items.action_items)} items")
except Exception as e:
    print(f"✗ Error: {e}")

print("\n4. Testing decision agent...")
try:
    decisions = workflow.decision_agent.extract(transcript)
    print(f"✓ Decisions: {len(decisions.decisions) if decisions else 0} items")
except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()

print("\n5. Testing NER agent...")
try:
    entities = workflow.ner_agent.extract(transcript)
    print(f"✓ Entities: {len(entities.people)} people found")
except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()

print("\n6. Testing risk agent...")
try:
    risks = workflow.risk_agent.extract(transcript)
    print(f"✓ Risks: {len(risks.risks) if risks else 0} risks")
except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()

print("\n7. Testing calendar agent...")
try:
    action_items = workflow.action_agent.extract(transcript)
    calendar_events = workflow.calendar_agent.create_events(action_items)
    print(f"✓ Calendar events: {len(calendar_events.events) if calendar_events else 0} events")
except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()
