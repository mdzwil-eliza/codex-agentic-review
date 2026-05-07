# PR: Improve Alert Webhook Retry Handling

## Product Motivation

Alert providers retry webhooks when they do not receive a clear success response. IncidentHub
should tolerate retries without creating duplicate incidents or confusing responders with repeated
timeline entries.

## What Changed

- Refines alert ingestion for repeated webhook deliveries.
- Preserves the ability to create separate incidents for genuinely different alerts.
- Returns a response that lets callers distinguish created incidents from retries.

## What Reviewers Should Care About

- Idempotency should be based on stable provider identity, not volatile payload details.
- Retries from the same provider should return the original incident.
- Different teams and providers should not accidentally dedupe into each other.
- Tests should prove retry behavior for same and distinct alerts.

## Suggested Codex Prompt

```text
Use the IncidentHub PR review skill to review this branch against main. Focus on alert idempotency,
dedupe scope, and missing retry tests.
```

## Facilitator Note

This branch contains an intentional defect for the review demo. Do not reveal the defect before the
agent performs the first-pass review.
