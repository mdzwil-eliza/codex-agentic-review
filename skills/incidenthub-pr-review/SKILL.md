---
name: incidenthub-pr-review
description: Review IncidentHub branches and pull request diffs against main for correctness, security, privacy, API behavior, and missing tests. Use when asked to review a review/* branch, inspect a PR-style change, or perform a first-pass code review in this repo.
disable-model-invocation: true
---

# IncidentHub PR Review

Use this skill for a first-pass review of an IncidentHub branch or PR-style diff against `main`.

## Workflow

1. Read `AGENTS.md`, `demo/decisions.md`, and the relevant fake PR description if one exists.
2. Inspect the diff against `main`.
3. Read the surrounding implementation and tests for any changed behavior.
4. Prioritize findings that affect production behavior.
5. Report only issues that are actionable and grounded in the code.

## Review Priorities

Check these areas first:

- Incident lifecycle correctness: status transitions, `resolved_at`, timeline events, audit logs.
- Authorization and privacy: private incidents, postmortems, dashboards, alert payloads.
- Idempotency: alert ingestion, webhook retries, duplicate detection.
- API contracts: request validation, response schemas, status codes.
- Test quality: missing behavior tests, misleading tests, tests that assert implementation details.
- Performance risks that follow from the diff, especially aggregate dashboard behavior.

Do not lead with broad style comments. Mention maintainability only when it creates a real review
risk.

## Output Format

Start with findings. Order by severity.

```markdown
## Findings

- Severity: High
  File: `path/to/file.py`
  Issue: What is wrong and when it happens.
  Impact: Why a user, responder, or operator would care.
  Suggested verification: The focused test or check that would prove it.

## Questions

- Any clarifying question that affects whether the change is correct.

## Summary

One or two sentences about the overall risk of the branch.
```

If there are no findings, say that clearly and mention any residual test gaps.

## Example Prompt

```text
Use the IncidentHub PR review skill to review this branch against main. Focus on bugs,
authz/privacy issues, missing tests, and behavior that does not match the PR description.
```
