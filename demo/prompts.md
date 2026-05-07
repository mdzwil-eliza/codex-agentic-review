# Demo Prompts

Use short prompts during the live demo. The audience should understand the task before the model
starts working.

## First Review

```text
Please review this branch against main. Prioritize bugs, security/privacy issues, and tests that
would fail in production-like edge cases.
```

## Reproduce a Finding

```text
For the most serious finding, add a focused pytest that fails on this branch and explain why it
captures the intended behavior.
```

## Fix

```text
Patch the bug with the smallest production-quality change. Keep the test focused and run the
relevant tests.
```

## Explain

```text
Summarize the review finding in plain English for the room. What made it easy to miss in a normal
review?
```
