# Project Summary: IncidentHub

IncidentHub is the base repository for an Agentic Code Review demo. It is a small incident
response API that software engineers can understand quickly: teams receive alerts, create
incidents, update incident status, add timeline notes, and draft postmortems.

## Why This App

Incident response is familiar to engineering audiences and creates realistic review risks without
requiring a long domain lecture. The codebase supports review scenarios around:

- authorization and private incident access
- incident lifecycle state transitions
- alert webhook idempotency
- auditability and timeline records
- internal-note leakage in postmortems
- dashboard scoping and aggregate correctness
- future concurrency, SLA, and performance branches

The base `main` branch is intentionally clean. Future branches should behave like fake pull
requests that introduce a plausible feature plus a focused defect.

## Architecture

The project uses a `src` layout with a compact FastAPI application:

```text
src/incident_hub/
  api.py                 FastAPI app factory and HTTP routes
  auth.py                current-user loading and authorization policies
  config.py              environment-backed settings
  database.py            SQLAlchemy engine/session helpers
  models.py              SQLAlchemy 2.0 ORM models
  schemas.py             Pydantic request/response models
  seed.py                deterministic demo data
  time.py                UTC timestamp helper
  services/
    alerts.py            alert ingest and idempotency
    dashboard.py         visible incident summary aggregation
    incidents.py         incident creation, listing, status changes, notes
    postmortems.py       markdown postmortem draft generation
```

Tests live in `tests/` and are written against the HTTP API using FastAPI's `TestClient`.

## Technology Choices

- **FastAPI** keeps the demo interactive through `/docs` and makes API contracts explicit.
- **SQLAlchemy 2.0** gives realistic persistence, relationships, unique constraints, and query
  behavior without adding migration complexity to the base branch.
- **SQLite** keeps local setup friction low while still supporting durable demo state.
- **Pydantic v2** validates request/response boundaries and keeps model serialization explicit.
- **pytest** provides fast red/green loops for review branches.
- **ruff** gives one modern, fast linting tool for import order and common Python issues.
- **uv** keeps setup commands short and repeatable.

## Domain Model

The core entities are:

- `Team`: an owning group such as Platform or Payments.
- `User`: an actor with a role: `admin`, `responder`, or `observer`.
- `Incident`: the main record, with severity, status, owner team, commander, privacy flag, and
  timestamps.
- `TimelineEvent`: a note or state-change record attached to an incident. Events can be marked
  internal so they are excluded from postmortem drafts.
- `Alert`: an external monitoring event. Alerts are idempotent by `(team_id, source, external_id)`.
- `AuditLog`: durable record of important mutations.

## Seeded Demo Users

| ID | Name | Role | Team |
| ---: | --- | --- | --- |
| 1 | Ada Lovelace | admin | Platform |
| 2 | Priya Shah | responder | Platform |
| 3 | Sam Rivera | responder | Payments |
| 4 | Olivia Chen | observer | Platform |

Most routes require the `X-User-Id` header.

## Main API Surface

- `GET /health`
- `GET /teams`
- `GET /users`
- `GET /incidents`
- `POST /incidents`
- `GET /incidents/{incident_id}`
- `PATCH /incidents/{incident_id}/status`
- `POST /incidents/{incident_id}/timeline`
- `POST /alerts`
- `GET /incidents/{incident_id}/postmortem`
- `GET /dashboard/summary`

## Base Branch Guarantees

The current baseline is meant to be boring and reliable:

- private incidents are hidden from other teams
- observers cannot mutate incident state
- responders cannot create or mutate another team's incidents
- alert ingest is idempotent for the same source/external ID/team
- resolved incidents cannot be reopened
- postmortem drafts exclude internal timeline notes
- dashboard summaries are scoped to what the actor can see

## Running Locally

```bash
uv sync --group dev
uv run pytest
uv run ruff check .
uv run incident-hub
```

The API docs are available at:

```text
http://127.0.0.1:8000/docs
```

## How to Use This for Agentic Review

Create review branches from `main`, each with a narrow fake PR. For example:

```bash
git checkout -b review/04-alert-idempotency
```

Then make one product change and intentionally introduce one review-worthy flaw. During the demo,
ask Codex to review the branch against `main`, prove the finding with a test, and patch it.

Suggested branches are documented in `demo/branch-guide.md`.
