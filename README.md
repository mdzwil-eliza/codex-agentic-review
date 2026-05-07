# IncidentHub

IncidentHub is a compact incident response API built for demonstrating agentic code review.
It models a tiny PagerDuty-style workflow: teams receive alerts, create incidents, assign
commanders, update status, record timeline notes, and draft postmortems.

The repository is intentionally small enough to understand during a live demo, while still
having realistic review surfaces: authorization, idempotency, state transitions, audit logs,
privacy, API contracts, and aggregate dashboard queries.

## Quickstart

```bash
uv sync --group dev
uv run pytest
uv run incident-hub
```

Then open:

```text
http://127.0.0.1:8000/docs
```

Most API routes require an `X-User-Id` header. Seeded demo users:

| User | ID | Role | Team |
| --- | ---: | --- | --- |
| Ada Lovelace | 1 | admin | Platform |
| Priya Shah | 2 | responder | Platform |
| Sam Rivera | 3 | responder | Payments |
| Olivia Chen | 4 | observer | Platform |

Example:

```bash
curl -H "X-User-Id: 2" http://127.0.0.1:8000/incidents
```

## Useful Commands

```bash
uv run pytest
uv run ruff check .
uv run uvicorn incident_hub.api:app --reload
```

## Demo Shape

`main` is the clean baseline. Review branches should be built as fake pull requests from this
base, each with a focused product change and one or two intentional defects. See
[`demo/branch-guide.md`](demo/branch-guide.md) for suggested branches.
