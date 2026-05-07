# IncidentHub Agent Instructions

IncidentHub is a compact FastAPI incident response API for demonstrating agentic code review.
`main` must stay clean and reliable; intentional defects belong only on `review/*` branches.

## Commands

- Install or refresh dependencies: `uv sync --group dev`
- Run tests: `uv run pytest`
- Run lint: `uv run ruff check .`
- Run the app: `uv run incident-hub`
- Run reload server: `uv run uvicorn incident_hub.api:app --reload`

## Review Priorities

When reviewing or changing code, prioritize:

- Correctness of incident lifecycle rules and state transitions.
- Authorization and privacy for private incidents, postmortems, dashboards, and alert payloads.
- Idempotency for alert ingestion and retry behavior.
- Auditability through timeline events and audit logs.
- API compatibility for request and response schemas.
- Tests that prove user-visible behavior, not implementation details.

## Working Rules

- Keep changes scoped to the active implementation phase or review branch.
- Do not introduce intentional defects on `main`.
- Do not stack `review/*` branches; each review branch must start from clean `main`.
- Prefer focused fixes and tests over broad refactors during review workflows.
- Add a failing pytest before patching a reviewed defect when the task is to prove a finding.
- Run `uv run pytest` and `uv run ruff check .` before marking a phase or fix complete.

## Demo Context

- `demo/implementation-plan.md` is the phase-gated build plan.
- `demo/decisions.md` records settled demo scope.
- `demo/phase-status.md` records completed phase gates.
- `demo/prompts.md` contains live demo prompts.
- `demo/facilitator-notes.md` contains presenter guidance.
