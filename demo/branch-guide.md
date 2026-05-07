# Branch Guide

`main` should stay clean and boring in the best possible way: all tests pass, the API is easy
to run, and the code is legible enough for an audience to follow.

Each review branch should be a fake pull request with a short product motivation and a focused
defect. The point is not to trick people with obscure syntax. The point is to show how an agentic
reviewer can inspect intent, trace behavior across files, write a repro test, and propose a fix.

## Suggested Branches

| Branch | Fake PR | Intended Finding |
| --- | --- | --- |
| `review/01-reopen-incidents` | Allow responders to reopen resolved incidents | Reopen skips lifecycle metadata, audit, or timeline behavior |
| `review/02-private-incident-sharing` | Add private incident sharing between teams | Private incident data leaks through an unprotected read path |
| `review/03-alert-webhook-retries` | Improve alert webhook retry handling | Duplicate retries create multiple incidents because dedupe is unstable |
| `review/04-postmortem-export` | Add richer postmortem export markdown | Internal notes or raw alert payload leak into publishable markdown |
| `review/05-dashboard-cards` | Add dashboard summary cards | Dashboard leaks private counts or ignores actor visibility |

Each branch has a fake PR description in `demo/pr-descriptions/`. Facilitator-only expected
findings live in `demo/expected-findings.md`.

## Demo Pattern

1. Checkout a branch.
2. Show the fake PR description.
3. Ask Codex CLI for a review against `main`.
4. Ask it to prove the highest-risk finding with a failing test.
5. Ask it to patch the issue.
6. Run tests and inspect the diff.
7. Use Codex app to explain the finding in human review language.

## Good Review Prompts

```text
Review this branch against main. Focus on correctness, security, privacy, and missing tests.
```

```text
Pick the highest-risk finding, write a failing pytest that demonstrates it, then patch the bug.
```

```text
Explain this finding as a GitHub PR review comment for a senior backend engineer.
```
