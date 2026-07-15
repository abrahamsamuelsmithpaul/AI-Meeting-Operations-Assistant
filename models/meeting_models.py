from typing import List
from pydantic import BaseModel


class MeetingClassification(BaseModel):
    pass


class MeetingSummary(BaseModel):
    pass


class ActionItems(BaseModel):
    pass


class MeetingWorkflowResult(BaseModel):
    meeting_type: MeetingClassification
    summary: MeetingSummary
    action_items: ActionItems
    
class Decision(BaseModel):
    decision: str
    impact: str
    reason: str


class Decisions(BaseModel):
    decisions: List[Decision]