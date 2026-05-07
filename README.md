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
[`demo/implementation-plan.md`](demo/implementation-plan.md) for the implementation plan and
[`demo/branch-guide.md`](demo/branch-guide.md) for suggested branches.

## Demo Materials

- [`AGENTS.md`](AGENTS.md): standing repo instructions for Codex.
- [`.codex/config.toml`](.codex/config.toml): project-scoped Codex operating boundaries.
- [`demo/decisions.md`](demo/decisions.md): settled scope for the one-hour facilitator-led demo.
- [`demo/codex-operating-model.md`](demo/codex-operating-model.md): how docs, instructions, skills, and config fit together.
- [`demo/pr-descriptions/`](demo/pr-descriptions): fake PR descriptions for each review branch.
- [`demo/expected-findings.md`](demo/expected-findings.md): facilitator-only answer key.
- [`demo/implementation-plan.md`](demo/implementation-plan.md): phase-gated build plan.
- [`demo/phase-status.md`](demo/phase-status.md): completed phase gates and verification evidence.
- [`demo/prompts.md`](demo/prompts.md): copy/paste prompts for the live review workflow.
- [`demo/facilitator-notes.md`](demo/facilitator-notes.md): guidance for running the room.

## Review Skills

- [`skills/incidenthub-pr-review`](skills/incidenthub-pr-review/SKILL.md): first-pass review of a fake PR branch against `main`.
- [`skills/incidenthub-repro-test`](skills/incidenthub-repro-test/SKILL.md): prove a finding with a focused failing pytest before patching.
- [`skills/incidenthub-review-comment`](skills/incidenthub-review-comment/SKILL.md): turn a technical finding into a human PR review comment.
