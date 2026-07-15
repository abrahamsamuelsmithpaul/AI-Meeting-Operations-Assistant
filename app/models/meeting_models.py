from __future__ import annotations
import os
import sys
from typing import List

# Prevent pydantic from scanning importlib entry points/plugins during
# model class construction which can be slow or hang on some systems.
os.environ["PYDANTIC_IGNORE_EXTRA"] = "ignore"

try:
    import pydantic.plugin._loader as _pyd_plugins
    _pyd_plugins.get_plugins = lambda: []
except Exception:
    pass

# Patch the entry_points method before any pydantic models are created
try:
    from importlib.metadata import Distribution
    original_entry_points = Distribution.entry_points
    Distribution.entry_points = property(lambda self: [])
except Exception:
    pass

from pydantic import BaseModel
from typing import Optional


class MeetingClassification(BaseModel):
    meeting_type: str
    confidence: float
    reason: str

class CalendarEvent(BaseModel):
    title: str
    owner: str
    date: str
    priority: str
    description: str


class CalendarEvents(BaseModel):
    events: List[CalendarEvent]
    
class MeetingSummary(BaseModel):
    meeting_objective: str
    executive_summary: str
    technical_summary: str
    business_summary: str
    overall_sentiment: str


class ActionItem(BaseModel):
    owner: str
    task: str
    deadline: str
    priority: str
    status: str
    reason: str = ""


class ActionItems(BaseModel):
    action_items: List[ActionItem]




class Decision(BaseModel):
    decision: str
    impact: str
    reason: str = ""


class Decisions(BaseModel):
    decisions: List[Decision]


class MeetingWorkflowResult(BaseModel):
    meeting_type: MeetingClassification
    summary: MeetingSummary
    action_items: ActionItems
    decisions: Decisions
    risks: 'Risks'
    entities: 'NamedEntities'
    calendar_events: 'CalendarEvents'


class NamedEntities(BaseModel):
    people: List[str]
    organizations: List[str]
    dates: List[str]
    times: List[str]
    projects: List[str]
    applications: List[str]
    tickets: List[str]
    topics: List[str]


class Risk(BaseModel):
    risk: str
    severity: str
    mitigation: str


class Risks(BaseModel):
    risks: List[Risk]


