import hashlib
import json

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from incident_hub.auth import require_team_write
from incident_hub.models import Alert, Incident, IncidentStatus, TimelineEventType, User
from incident_hub.schemas import AlertIngest
from incident_hub.services.incidents import _audit, add_timeline_event


def _payload_fingerprint(payload: dict) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def ingest_alert(session: Session, actor: User, payload: AlertIngest) -> tuple[Incident, bool]:
    require_team_write(actor, payload.team_id)
    payload_fingerprint = _payload_fingerprint(payload.payload)

    existing_alert = session.scalar(
        select(Alert)
        .options(selectinload(Alert.incident).selectinload(Incident.timeline_events))
        .where(
            Alert.team_id == payload.team_id,
            Alert.source == payload.source,
            Alert.external_id == payload.external_id,
            Alert.payload_fingerprint == payload_fingerprint,
        )
    )
    if existing_alert is not None:
        return existing_alert.incident, False

    incident = Incident(
        title=payload.title,
        description=payload.description,
        severity=payload.severity,
        status=IncidentStatus.OPEN,
        team_id=payload.team_id,
        commander_id=actor.id,
        private=False,
    )
    session.add(incident)
    session.flush()

    alert = Alert(
        team_id=payload.team_id,
        incident_id=incident.id,
        source=payload.source,
        external_id=payload.external_id,
        title=payload.title,
        severity=payload.severity,
        payload_fingerprint=payload_fingerprint,
        payload=payload.payload,
    )
    session.add(alert)
    add_timeline_event(
        session,
        incident,
        actor,
        TimelineEventType.ALERT_RECEIVED,
        f"Alert received from {payload.source}: {payload.title}",
    )
    _audit(
        session,
        actor,
        "alert.ingested",
        "incident",
        incident.id,
        {"source": payload.source, "external_id": payload.external_id},
    )
    session.flush()
    session.refresh(incident, attribute_names=["timeline_events"])
    return incident, True
