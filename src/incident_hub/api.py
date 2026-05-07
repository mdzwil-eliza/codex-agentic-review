from collections.abc import Generator
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException, Response, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from incident_hub.auth import load_active_user
from incident_hub.config import Settings
from incident_hub.database import init_database, make_engine, make_session_factory, session_scope
from incident_hub.models import Incident, IncidentShare, Team, User
from incident_hub.schemas import (
    AlertIngest,
    AlertIngestResult,
    DashboardSummary,
    IncidentCreate,
    IncidentRead,
    IncidentShareCreate,
    IncidentShareRead,
    IncidentStatusUpdate,
    PostmortemDraft,
    TeamRead,
    TimelineEventCreate,
    TimelineEventRead,
    UserRead,
)
from incident_hub.seed import seed_demo_data
from incident_hub.services import alerts, dashboard, incidents, postmortems


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings.from_env()
    engine = make_engine(settings.database_url)
    session_factory = make_session_factory(engine)

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        init_database(engine)
        if settings.seed_demo_data:
            with session_factory() as session:
                seed_demo_data(session)
        yield
        engine.dispose()

    app = FastAPI(
        title="IncidentHub",
        version="0.1.0",
        summary="Incident response API for agentic code review demos",
        lifespan=lifespan,
    )

    def get_session() -> Generator[Session]:
        yield from session_scope(session_factory)

    def get_current_user(
        session: Annotated[Session, Depends(get_session)],
        x_user_id: Annotated[int | None, Header(alias="X-User-Id")] = None,
    ) -> User:
        return load_active_user(session, x_user_id)

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/teams", response_model=list[TeamRead])
    def list_teams(session: Annotated[Session, Depends(get_session)]) -> list[Team]:
        return list(session.scalars(select(Team).order_by(Team.id)))

    @app.get("/users", response_model=list[UserRead])
    def list_users(session: Annotated[Session, Depends(get_session)]) -> list[User]:
        return list(session.scalars(select(User).order_by(User.id)))

    @app.get("/incidents", response_model=list[IncidentRead])
    def list_incidents(
        session: Annotated[Session, Depends(get_session)],
        actor: Annotated[User, Depends(get_current_user)],
        include_private: bool = True,
    ) -> list[Incident]:
        return incidents.list_incidents(session, actor, include_private=include_private)

    @app.post("/incidents", response_model=IncidentRead, status_code=status.HTTP_201_CREATED)
    def create_incident(
        payload: IncidentCreate,
        session: Annotated[Session, Depends(get_session)],
        actor: Annotated[User, Depends(get_current_user)],
    ) -> Incident:
        return incidents.create_incident(session, actor, payload)

    @app.get("/incidents/{incident_id}", response_model=IncidentRead)
    def get_incident(
        incident_id: int,
        session: Annotated[Session, Depends(get_session)],
        actor: Annotated[User, Depends(get_current_user)],
    ) -> Incident:
        incident = incidents.get_incident(session, actor, incident_id)
        if incident is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incident not found")
        return incident

    @app.patch("/incidents/{incident_id}/status", response_model=IncidentRead)
    def update_status(
        incident_id: int,
        payload: IncidentStatusUpdate,
        session: Annotated[Session, Depends(get_session)],
        actor: Annotated[User, Depends(get_current_user)],
    ) -> Incident:
        incident = incidents.get_incident(session, actor, incident_id)
        if incident is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incident not found")
        return incidents.update_incident_status(session, actor, incident, payload)

    @app.post(
        "/incidents/{incident_id}/shares",
        response_model=IncidentShareRead,
        status_code=status.HTTP_201_CREATED,
    )
    def share_incident(
        incident_id: int,
        payload: IncidentShareCreate,
        session: Annotated[Session, Depends(get_session)],
        actor: Annotated[User, Depends(get_current_user)],
    ) -> IncidentShare:
        return incidents.share_incident_with_team(session, actor, incident_id, payload)

    @app.post(
        "/incidents/{incident_id}/timeline",
        response_model=TimelineEventRead,
        status_code=status.HTTP_201_CREATED,
    )
    def add_timeline_note(
        incident_id: int,
        payload: TimelineEventCreate,
        session: Annotated[Session, Depends(get_session)],
        actor: Annotated[User, Depends(get_current_user)],
    ):
        incident = incidents.get_incident(session, actor, incident_id)
        if incident is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incident not found")
        return incidents.add_note(session, actor, incident, payload)

    @app.post("/alerts", response_model=AlertIngestResult, status_code=status.HTTP_201_CREATED)
    def ingest_alert(
        payload: AlertIngest,
        response: Response,
        session: Annotated[Session, Depends(get_session)],
        actor: Annotated[User, Depends(get_current_user)],
    ) -> AlertIngestResult:
        incident, created = alerts.ingest_alert(session, actor, payload)
        if not created:
            response.status_code = status.HTTP_200_OK
        return AlertIngestResult(incident=IncidentRead.model_validate(incident), created=created)

    @app.get("/incidents/{incident_id}/postmortem", response_model=PostmortemDraft)
    def get_postmortem_draft(
        incident_id: int,
        session: Annotated[Session, Depends(get_session)],
        actor: Annotated[User, Depends(get_current_user)],
    ) -> PostmortemDraft:
        incident = session.scalar(
            select(Incident)
            .options(selectinload(Incident.timeline_events))
            .where(Incident.id == incident_id)
        )
        if incident is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incident not found")
        incidents.get_incident(session, actor, incident_id)
        return PostmortemDraft(
            incident_id=incident.id,
            title=f"Postmortem: {incident.title}",
            markdown=postmortems.draft_postmortem(incident),
        )

    @app.get("/dashboard/summary", response_model=DashboardSummary)
    def dashboard_summary(
        session: Annotated[Session, Depends(get_session)],
        actor: Annotated[User, Depends(get_current_user)],
    ) -> dict:
        visible = incidents.list_incidents(session, actor, include_private=True)
        return dashboard.summarize_incidents(visible)

    return app


app = create_app()
