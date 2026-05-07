# PR: Add Dashboard Summary Cards

## Product Motivation

Responders want a quick dashboard that summarizes active incidents, severe incidents, and team
workload. The dashboard should help teams prioritize work without opening every incident manually.

## What Changed

- Adds more summary cards to the existing dashboard endpoint.
- Groups incidents by status, severity, and team.
- Prepares the dashboard for a future UI that can show operational health at a glance.

## What Reviewers Should Care About

- Aggregates must respect the current actor's visibility.
- Private incident counts can leak sensitive information even without titles or descriptions.
- Dashboard logic should not introduce per-incident database lookups that will get expensive.
- Tests should cover responder visibility across Platform and Payments users.

## Suggested Codex Prompt

```text
Use the IncidentHub PR review skill to review this branch against main. Focus on aggregate privacy,
actor visibility, and dashboard query behavior.
```

## Facilitator Note

This branch contains an intentional defect for the review demo. Do not reveal the defect before the
agent performs the first-pass review.
