from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from incident_hub.auth import (
    require_incident_view,
    require_responder,
    require_status_transition,
    require_team_write,
)
from incident_hub.models import (
    AuditLog,
    Incident,
    IncidentShare,
    IncidentStatus,
    Team,
    TimelineEvent,
    TimelineEventType,
    User,
)
from incident_hub.schemas import (
    IncidentCreate,
    IncidentShareCreate,
    IncidentStatusUpdate,
    TimelineEventCreate,
)
from incident_hub.time import utc_now


def _audit(
    session: Session,
    actor: User | None,
    action: str,
    resource_type: str,
    resource_id: int,
    details: dict,
) -> None:
    session.add(
        AuditLog(
            actor_id=actor.id if actor else None,
            action=action,
            resource_type=resource_type,
            resource_id=resource_id,
            details=details,
        )
    )


def add_timeline_event(
    session: Session,
    incident: Incident,
    actor: User | None,
    event_type: TimelineEventType,
    message: str,
    *,
    internal: bool = False,
) -> TimelineEvent:
    event = TimelineEvent(
        incident_id=incident.id,
        actor_id=actor.id if actor else None,
        event_type=event_type,
        message=message,
        internal=internal,
    )
    session.add(event)
    return event


def get_incident(session: Session, actor: User, incident_id: int) -> Incident | None:
    incident = session.scalar(
        select(Incident)
        .options(selectinload(Incident.shares), selectinload(Incident.timeline_events))
        .where(Incident.id == incident_id)
    )
    if incident is None:
        return None
    require_incident_view(actor, incident)
    return incident


def list_incidents(
    session: Session,
    actor: User,
    *,
    include_private: bool = True,
) -> list[Incident]:
    statement = (
        select(Incident)
        .options(selectinload(Incident.shares), selectinload(Incident.timeline_events))
        .order_by(Incident.created_at.desc())
    )
    incidents = list(session.scalars(statement))
    visible = [incident for incident in incidents if _is_visible_for_listing(actor, incident)]
    if not include_private:
        visible = [incident for incident in visible if not incident.private]
    return visible


def _is_visible_for_listing(actor: User, incident: Incident) -> bool:
    try:
        require_incident_view(actor, incident)
    except Exception:
        return False
    return True


def create_incident(session: Session, actor: User, payload: IncidentCreate) -> Incident:
    team_id = payload.team_id or actor.team_id
    require_team_write(actor, team_id)

    incident = Incident(
        title=payload.title,
        description=payload.description,
        severity=payload.severity,
        status=IncidentStatus.OPEN,
        team_id=team_id,
        commander_id=payload.commander_id or actor.id,
        private=payload.private,
    )
    session.add(incident)
    session.flush()

    add_timeline_event(
        session,
        incident,
        actor,
        TimelineEventType.NOTE,
        f"Incident opened by {actor.name}.",
    )
    _audit(
        session,
        actor,
        "incident.created",
        "incident",
        incident.id,
        {"severity": incident.severity, "team_id": incident.team_id, "private": incident.private},
    )
    session.flush()
    session.refresh(incident, attribute_names=["timeline_events"])
    return incident


def share_incident_with_team(
    session: Session,
    actor: User,
    incident_id: int,
    payload: IncidentShareCreate,
) -> IncidentShare:
    require_responder(actor)
    incident = session.get(Incident, incident_id)
    if incident is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incident not found")

    if session.get(Team, payload.team_id) is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Team not found")

    share = session.scalar(
        select(IncidentShare).where(
            IncidentShare.incident_id == incident.id,
            IncidentShare.team_id == payload.team_id,
        )
    )
    if share is None:
        share = IncidentShare(
            incident_id=incident.id,
            team_id=payload.team_id,
            created_by_id=actor.id,
            note=payload.note,
        )
        session.add(share)
        _audit(
            session,
            actor,
            "incident.shared",
            "incident",
            incident.id,
            {"team_id": payload.team_id},
        )
        session.flush()

    return share


def update_incident_status(
    session: Session,
    actor: User,
    incident: Incident,
    payload: IncidentStatusUpdate,
) -> Incident:
    require_team_write(actor, incident.team_id)
    require_status_transition(incident.status, payload.status)

    previous = incident.status
    if previous == payload.status:
        return incident

    incident.status = payload.status
    incident.updated_at = utc_now()
    if payload.status == IncidentStatus.RESOLVED:
        incident.resolved_at = utc_now()
    elif previous == IncidentStatus.RESOLVED:
        incident.resolved_at = None

    message = payload.message or f"Status changed from {previous.value} to {payload.status.value}."
    add_timeline_event(session, incident, actor, TimelineEventType.STATUS_CHANGE, message)
    _audit(
        session,
        actor,
        "incident.status_changed",
        "incident",
        incident.id,
        {"from": previous.value, "to": payload.status.value},
    )
    session.flush()
    session.refresh(incident, attribute_names=["timeline_events"])
    return incident


def add_note(
    session: Session,
    actor: User,
    incident: Incident,
    payload: TimelineEventCreate,
) -> TimelineEvent:
    require_team_write(actor, incident.team_id)
    event = add_timeline_event(
        session,
        incident,
        actor,
        TimelineEventType.NOTE,
        payload.message,
        internal=payload.internal,
    )
    _audit(
        session,
        actor,
        "incident.note_added",
        "incident",
        incident.id,
        {"internal": payload.internal},
    )
    session.flush()
    return event
