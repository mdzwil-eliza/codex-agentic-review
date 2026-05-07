# Branch Guide

`main` should stay clean and boring in the best possible way: all tests pass, the API is easy
to run, and the code is legible enough for an audience to follow.

Each review branch should be a fake pull request with a short product motivation and a focused
defect. The point is not to trick people with obscure syntax. The point is to show how an agentic
reviewer can inspect intent, trace behavior across files, write a repro test, and propose a fix.

## Suggested Branches

| Branch | Fake PR | Intended Finding |
| --- | --- | --- |
| `review/01-status-transition-bug` | Allow reopening resolved incidents | Reopen skips audit/timeline records or violates incident lifecycle policy |
| `review/02-severity-escalation-bug` | Auto-escalate stale SEV2 incidents to SEV1 | Time comparison uses naive local time or escalates mitigated incidents |
| `review/03-private-incident-authz` | Add private incident sharing | Other teams can read private incidents through list or postmortem endpoint |
| `review/04-alert-idempotency` | Support webhook retries from alert providers | Duplicate retries create multiple incidents because dedupe key is incomplete |
| `review/05-postmortem-pii-leak` | Add richer postmortem exports | Internal timeline notes or raw alert payload leak into published markdown |
| `review/06-sla-timezone-bug` | Add business-hour SLA calculations | SLA deadline is wrong around timezone or daylight saving transitions |
| `review/07-dashboard-performance` | Add team dashboard cards | Summary endpoint performs one query per incident or leaks private counts |
| `review/08-concurrent-resolve-race` | Let responders resolve from mobile and web | Two concurrent resolves can create duplicate terminal events |
| `review/09-misleading-tests` | Add tests for alert ingest | Tests assert current implementation details instead of desired idempotency |
| `review/10-input-validation` | Render incident notes as markdown | Unsafe HTML/JavaScript can be returned to clients for rendering |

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
