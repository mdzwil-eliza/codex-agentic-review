from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from incident_hub.models import Incident, IncidentStatus, Role, User


class PermissionDenied(HTTPException):
    def __init__(self, detail: str = "Not allowed") -> None:
        super().__init__(status_code=status.HTTP_403_FORBIDDEN, detail=detail)


def load_active_user(session: Session, user_id: int | None) -> User:
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="X-User-Id is required",
        )

    user = session.get(User, user_id)
    if user is None or not user.is_active:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unknown user")
    return user


def can_view_incident(user: User, incident: Incident) -> bool:
    if user.role == Role.ADMIN:
        return True
    if incident.team_id == user.team_id:
        return True
    if any(share.team_id == user.team_id for share in incident.shares):
        return True
    return not incident.private


def require_incident_view(user: User, incident: Incident) -> None:
    if not can_view_incident(user, incident):
        raise PermissionDenied("Incident is private to another team")


def require_responder(user: User) -> None:
    if user.role not in {Role.ADMIN, Role.RESPONDER}:
        raise PermissionDenied("Responder role is required")


def require_team_write(user: User, team_id: int) -> None:
    require_responder(user)
    if user.role != Role.ADMIN and user.team_id != team_id:
        raise PermissionDenied("Cannot modify another team's incident")


def require_status_transition(current: IncidentStatus, target: IncidentStatus) -> None:
    allowed = {
        IncidentStatus.OPEN: {IncidentStatus.MITIGATED, IncidentStatus.RESOLVED},
        IncidentStatus.MITIGATED: {IncidentStatus.OPEN, IncidentStatus.RESOLVED},
        IncidentStatus.RESOLVED: set(),
    }
    if target == current:
        return
    if target not in allowed[current]:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Cannot transition incident from {current.value} to {target.value}",
        )
