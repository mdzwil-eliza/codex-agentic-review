from sqlalchemy import select
from sqlalchemy.orm import Session

from incident_hub.models import (
    Incident,
    IncidentStatus,
    Role,
    Severity,
    Team,
    TimelineEvent,
    TimelineEventType,
    User,
)


def seed_demo_data(session: Session) -> None:
    if session.scalar(select(Team).limit(1)) is not None:
        return

    platform = Team(id=1, name="Platform", slug="platform")
    payments = Team(id=2, name="Payments", slug="payments")
    session.add_all([platform, payments])

    users = [
        User(
            id=1,
            name="Ada Lovelace",
            email="ada@example.com",
            role=Role.ADMIN,
            team=platform,
        ),
        User(
            id=2,
            name="Priya Shah",
            email="priya@example.com",
            role=Role.RESPONDER,
            team=platform,
        ),
        User(
            id=3,
            name="Sam Rivera",
            email="sam@example.com",
            role=Role.RESPONDER,
            team=payments,
        ),
        User(
            id=4,
            name="Olivia Chen",
            email="olivia@example.com",
            role=Role.OBSERVER,
            team=platform,
        ),
    ]
    session.add_all(users)
    session.flush()

    incident = Incident(
        id=1,
        title="Checkout latency above SLO",
        description="p95 checkout latency exceeded the 1.2s SLO after the morning deploy.",
        severity=Severity.SEV2,
        status=IncidentStatus.OPEN,
        team=payments,
        commander_id=3,
        private=False,
    )
    private_incident = Incident(
        id=2,
        title="Suspected credential exposure",
        description="A token was pasted into an internal support transcript.",
        severity=Severity.SEV1,
        status=IncidentStatus.MITIGATED,
        team=platform,
        commander_id=2,
        private=True,
    )
    session.add_all([incident, private_incident])
    session.flush()

    session.add_all(
        [
            TimelineEvent(
                incident_id=1,
                actor_id=3,
                event_type=TimelineEventType.NOTE,
                message="Payments responder started investigation.",
            ),
            TimelineEvent(
                incident_id=2,
                actor_id=2,
                event_type=TimelineEventType.NOTE,
                message="Token revoked and affected service credentials rotated.",
            ),
            TimelineEvent(
                incident_id=2,
                actor_id=2,
                event_type=TimelineEventType.NOTE,
                message="Internal transcript contains the raw token value.",
                internal=True,
            ),
        ]
    )
    session.commit()
