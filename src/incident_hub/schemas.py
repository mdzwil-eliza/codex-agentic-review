from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from incident_hub.models import IncidentStatus, Role, Severity, TimelineEventType


class TeamRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    slug: str


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str
    role: Role
    team_id: int


class TimelineEventRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    incident_id: int
    actor_id: int | None
    event_type: TimelineEventType
    message: str
    internal: bool
    created_at: datetime


class IncidentCreate(BaseModel):
    title: str = Field(min_length=3, max_length=160)
    description: str = Field(default="", max_length=4000)
    severity: Severity
    team_id: int | None = None
    commander_id: int | None = None
    private: bool = False


class IncidentStatusUpdate(BaseModel):
    status: IncidentStatus
    message: str = Field(default="", max_length=1000)


class IncidentShareCreate(BaseModel):
    team_id: int
    note: str = Field(default="", max_length=500)


class IncidentShareRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    incident_id: int
    team_id: int
    created_by_id: int | None
    note: str
    created_at: datetime


class TimelineEventCreate(BaseModel):
    message: str = Field(min_length=1, max_length=2000)
    internal: bool = False


class IncidentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    severity: Severity
    status: IncidentStatus
    team_id: int
    commander_id: int | None
    private: bool
    created_at: datetime
    updated_at: datetime
    resolved_at: datetime | None
    timeline_events: list[TimelineEventRead] = []


class AlertIngest(BaseModel):
    source: str = Field(min_length=2, max_length=80)
    external_id: str = Field(min_length=2, max_length=120)
    title: str = Field(min_length=3, max_length=160)
    description: str = Field(default="", max_length=4000)
    severity: Severity
    team_id: int
    payload: dict[str, Any] = Field(default_factory=dict)


class AlertIngestResult(BaseModel):
    incident: IncidentRead
    created: bool


class PostmortemDraft(BaseModel):
    incident_id: int
    title: str
    markdown: str


class DashboardSummary(BaseModel):
    total: int
    open: int
    mitigated: int
    resolved: int
    sev1_open: int
    by_team: dict[str, int]
