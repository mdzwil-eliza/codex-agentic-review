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
