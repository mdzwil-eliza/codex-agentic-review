# Phase Status

This file records completed implementation phases for the IncidentHub agentic code review demo.
Future agents should check this file before starting the next phase.

## Phase 0: Decisions And Scope

Status: passed.

Evidence:

- `demo/decisions.md` exists.
- Skill location is explicit: `skills/`.
- PR mode is explicit: local branches only.
- The five review branches are confirmed.

## Phase 1: Clean Baseline

Status: passed.

Evidence:

- `main` is the clean baseline for future fake PR branches.
- Top-level `README.md` explains the app, quickstart, and demo materials.
- Phase 1 verification commands passed on 2026-05-07.

Verification:

```bash
uv sync --group dev
uv run pytest
uv run ruff check .
```

Result:

```text
16 passed
All checks passed!
```

## Phase 2: Codex Operating Agreement

Status: passed.

Evidence:

- `AGENTS.md` exists and defines the repo working agreement for Codex.
- `.codex/config.toml` exists and demonstrates project-scoped operating boundaries.
- `demo/codex-operating-model.md` explains repo docs, agent instructions, skills, and config.
- Top-level `README.md` links to the new Phase 2 materials.
- Phase 2 verification commands passed on 2026-05-07.

Verification:

```bash
uv run pytest
uv run ruff check .
```

Result:

```text
16 passed
All checks passed!
```

## Phase 3: Review Skills

Status: passed.

Evidence:

- `skills/incidenthub-pr-review/SKILL.md` exists.
- `skills/incidenthub-repro-test/SKILL.md` exists.
- `skills/incidenthub-review-comment/SKILL.md` exists.
- Top-level `README.md`, `demo/codex-operating-model.md`, and `demo/prompts.md` reference the skills.
- Phase 3 verification commands passed on 2026-05-07.

Verification:

```bash
uv run pytest
uv run ruff check .
```

Result:

```text
16 passed
All checks passed!
```

## Phase 4: Demo Materials

Status: passed.

Evidence:

- Five fake PR descriptions exist in `demo/pr-descriptions/`.
- `demo/expected-findings.md` exists as the facilitator answer key.
- `demo/branch-guide.md` matches the confirmed five-branch plan.
- `demo/prompts.md` and `demo/facilitator-notes.md` support the live review workflow.
- Phase 4 verification commands passed on 2026-05-07.

Verification:

```bash
uv run pytest
uv run ruff check .
```

Result:

```text
16 passed
All checks passed!
```
