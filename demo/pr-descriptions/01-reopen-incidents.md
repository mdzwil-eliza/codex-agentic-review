# PR: Allow Responders To Reopen Resolved Incidents

## Product Motivation

Incident responders sometimes mark an incident resolved and then discover the customer impact is
still happening. They need a fast way to reopen the incident without creating a duplicate record or
losing the original timeline.

## What Changed

- Adds support for moving a resolved incident back to an active state.
- Keeps the existing incident, commander, timeline, and postmortem context.
- Lets responders continue the same incident response thread when impact returns.

## What Reviewers Should Care About

- The incident lifecycle should remain clear and auditable.
- `resolved_at` should reflect whether the incident is currently resolved.
- Reopening should leave enough timeline and audit evidence for a postmortem.
- Existing closed incidents should not silently become ambiguous.

## Suggested Codex Prompt

```text
Use the IncidentHub PR review skill to review this branch against main. Focus on lifecycle
correctness, auditability, and tests for reopening a resolved incident.
```

## Facilitator Note

This branch contains an intentional defect for the review demo. Do not reveal the defect before the
agent performs the first-pass review.
