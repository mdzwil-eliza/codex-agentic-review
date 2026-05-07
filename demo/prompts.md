# Demo Prompts

Use short prompts during the live demo. The audience should understand the task before the model
starts working.

## Branch Setup

```text
Read the fake PR description in demo/pr-descriptions for this branch, then summarize the intended
product change and the highest-risk areas to review.
```

## First Review

```text
Use the IncidentHub PR review skill to review this branch against main. Prioritize bugs,
security/privacy issues, and tests that would fail in production-like edge cases.
```

## Reproduce a Finding

```text
Use the IncidentHub repro-test skill for the most serious finding. Add a focused pytest that fails
on this branch and explain why it captures the intended behavior.
```

## Fix

```text
Patch the bug with the smallest production-quality change. Keep the test focused and run the
relevant tests.
```

## Verify

```text
Run the relevant tests, then run uv run pytest and uv run ruff check . Summarize what passed and
what changed.
```

## Explain

```text
Use the IncidentHub review-comment skill to summarize the finding as a concise PR review comment.
What made it easy to miss in a normal review?
```
