# PR: Add Private Incident Sharing Between Teams

## Product Motivation

Private incidents sometimes need help from another team. Platform may need Payments to view a
private incident during a cross-team outage without making every private incident visible to every
responder.

## What Changed

- Adds a way to share selected private incidents with another team or responder.
- Preserves the existing private incident flag.
- Lets shared responders inspect enough context to help with mitigation.

## What Reviewers Should Care About

- Private incidents should stay hidden unless explicitly shared.
- Listing, detail, dashboard, and postmortem routes should enforce the same visibility model.
- Sharing should be narrow and intentional, not a shortcut around `require_incident_view`.
- Tests should cover both shared access and non-shared denial.

## Suggested Codex Prompt

```text
Use the IncidentHub PR review skill to review this branch against main. Focus on authorization,
privacy, and whether every read path respects private incident sharing.
```

## Facilitator Note

This branch contains an intentional defect for the review demo. Do not reveal the defect before the
agent performs the first-pass review.
