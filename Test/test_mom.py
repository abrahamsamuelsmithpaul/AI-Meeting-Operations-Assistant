import sys
from pathlib import Path

# Add project root
PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.workflows.meeting_workflow import MeetingWorkflow
from app.generators.mom_generator import MOMGenerator

# Load transcript
transcript = (
    PROJECT_ROOT
    / "data"
    / "transcripts"
    / "daily_scrum.txt"
).read_text(encoding="utf-8")

# Run workflow
workflow = MeetingWorkflow()

analysis = workflow.execute(transcript)

# Generate MOM
generator = MOMGenerator()

mom = generator.generate(analysis)

print(mom)

# Save to file
output_dir = PROJECT_ROOT / "output"
output_dir.mkdir(exist_ok=True)

output_file = output_dir / "minutes_of_meeting.md"

output_file.write_text(
    mom,
    encoding="utf-8"
)

print("\n--------------------------------")
print("MOM saved successfully!")
print(output_file)