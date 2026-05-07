# Facilitator Notes

IncidentHub is intentionally not a polished product. It is a teaching surface for agentic code
review. Keep the room focused on the review workflow:

- What changed?
- What behavior did the PR intend?
- What could go wrong?
- Can the agent prove the issue with a test?
- Can it patch the issue without broad unrelated churn?

The best branches are small. A good branch should fit on one screen of `git diff --stat`, have a
one-paragraph fake PR description, and contain one clear defect.

When possible, ask Codex to review before you reveal the hidden issue. The moment lands better when
the finding emerges from code reading instead of from the facilitator.

## Session Shape

The full session is one hour. Plan for about 45 minutes of content and 15 minutes of questions.
Use one branch for the full loop and keep one or two branches ready for shorter follow-up reviews.

Recommended flow:

1. Start on `main` and show the operating layers: `README.md`, `AGENTS.md`, skills, and config.
2. Switch to one `review/*` branch.
3. Read the matching fake PR description from `demo/pr-descriptions/`.
4. Ask Codex CLI for a first-pass review against `main`.
5. Ask Codex to prove the highest-risk finding with a failing pytest.
6. Ask Codex to patch and verify the fix.
7. Use Codex app to turn the finding into a human PR review comment.
8. Close with the cloud-agent talk track: this same first-pass review loop can run asynchronously.

## Branch Selection

Best primary branch: `review/02-private-incident-sharing`.

Why: authorization and privacy are easy for the room to understand, the stakes are real, and the
review finding can be explained without deep incident-management domain knowledge.

Good backup branches:

- `review/03-alert-webhook-retries` for idempotency.
- `review/04-postmortem-export` for publishable-output privacy.

## Facilitator Safety

- Keep `demo/expected-findings.md` open only for yourself.
- Do not reveal the expected finding before Codex reviews the branch.
- If Codex finds a different valid issue, acknowledge it, then ask it to inspect the intended risk
  area from the PR description.
- If the first generated test is too broad, ask for a narrower pytest that proves one behavior.
- If the patch grows too large, ask for the smallest fix that preserves the existing API contract.
