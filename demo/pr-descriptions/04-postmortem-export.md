# PR: Add Richer Postmortem Export Markdown

## Product Motivation

Incident commanders need a cleaner markdown export that can be pasted into a customer-facing or
leadership-facing postmortem. The export should summarize impact, timeline, and follow-ups without
requiring manual copying from several API responses.

## What Changed

- Expands the postmortem draft markdown with richer incident context.
- Adds more timeline and alert details to help commanders write faster postmortems.
- Keeps the existing draft endpoint as the main export path.

## What Reviewers Should Care About

- Publishable markdown must not include internal-only notes.
- Raw alert payloads may contain customer identifiers, tokens, or noisy provider internals.
- The endpoint should respect the same incident visibility checks as other private incident reads.
- Tests should cover internal notes and sensitive alert payload fields.

## Suggested Codex Prompt

```text
Use the IncidentHub PR review skill to review this branch against main. Focus on privacy,
publishable output, and whether postmortem exports leak internal incident data.
```

## Facilitator Note

This branch contains an intentional defect for the review demo. Do not reveal the defect before the
agent performs the first-pass review.
