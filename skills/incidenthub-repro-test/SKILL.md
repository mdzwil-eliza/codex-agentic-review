---
name: incidenthub-repro-test
description: Prove an IncidentHub review finding by writing a focused failing pytest before patching the implementation. Use after a review identifies a correctness, authorization, privacy, idempotency, or API behavior issue.
disable-model-invocation: true
---

# IncidentHub Repro Test

Use this skill after a review identifies a high-risk finding that should be proven with a test.

## Workflow

1. Pick one finding. Prefer the highest-risk user-visible behavior.
2. State the intended behavior in one sentence.
3. Find the closest existing test file and fixture pattern.
4. Add one focused pytest that fails on the current branch.
5. Run the narrowest relevant test command and confirm the failure.
6. Patch the smallest production-quality fix.
7. Run the focused test, then `uv run pytest` and `uv run ruff check .`.

## Test Guidelines

- Test API behavior through `TestClient` when the issue is route-visible.
- Use existing seeded users and `auth()` helpers where possible.
- Assert user-visible outcomes: status code, response body, created timeline event, audit-relevant
  behavior, or privacy boundary.
- Avoid asserting internal implementation details unless the contract is internal by design.
- Keep the test name specific enough to describe the regression.

## Patch Guidelines

- Fix the behavior at the ownership boundary that already enforces similar rules.
- Avoid broad refactors while proving a review finding.
- Preserve existing API contracts unless the review finding is that the contract is wrong.
- Do not add compatibility shims for unshipped demo-branch behavior.

## Output Format

```markdown
## Repro

Intended behavior: ...
Test added: `tests/test_...py::test_...`
Initial result: failed because ...

## Fix

Implementation change: ...

## Verification

- `uv run pytest tests/test_...py::test_...`
- `uv run pytest`
- `uv run ruff check .`
```

## Example Prompt

```text
Use the IncidentHub repro-test skill for the highest-risk finding. Write a failing pytest first,
then patch the implementation.
```
