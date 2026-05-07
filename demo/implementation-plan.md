# Agentic Code Review Implementation Plan

This repo is the follow-on demo after `codex-foundations`. The foundations repo shows how Codex
gets better when a codebase has context, instructions, skills, and configuration. This repo shows
how those same building blocks become a repeatable code review workflow for software engineering
teams.

The core message:

> Hands-on demo of how to automate the first pass of code review with agents so engineers get time
> back on one of the most expensive recurring parts of their week.

IncidentHub is intentionally small, but the review surface is realistic: authorization, privacy,
idempotency, state transitions, audit logs, API contracts, tests, and dashboard queries.

## Build Rule

Build this repo in phases. Each phase depends on the previous phase being complete and verified.

An agent working on a phase must:

- Read this file before starting.
- Confirm the previous phase exit gate has passed.
- Keep changes scoped to the current phase.
- Run the phase verification commands before marking the phase complete.
- Stop and ask for clarification if the phase depends on an unanswered decision.

Do not build review branches until the `main` branch assets are complete. Do not stack review
branches on each other. Every `review/*` branch should be created from the same clean `main`.

## Demo Outcome

By the end of the demo, engineers should understand how to:

- Ask Codex CLI for a first-pass review of a branch or PR.
- Encode team review standards in repo instructions and skills.
- Have Codex prove a finding with a failing test before patching code.
- Use Codex app to turn technical findings into clear human review comments.
- Keep review automation bounded by tests, linting, config, and human judgment.

## Phase 0: Decisions And Scope

Purpose: settle the demo shape before agents build artifacts that may need to be rewritten.

Prerequisite: none.

Agent should build:

- A short decision record in `demo/decisions.md`.
- Answers to the highest-impact open questions in this plan.
- A final list of Codex surfaces that the demo must cover.

Minimum decisions:

- Demo mode: facilitator-led, one-hour session, with 45 minutes of content and 15 minutes for Q&A.
- PR mode: local review branches only.
- Skill location: `skills/`.
- Required live surfaces: Codex CLI, Codex app, repo instructions, project skills, project config,
  and Git branches.
- Talk-track surfaces: cloud agents only.
- Out-of-scope surfaces: SDK/API automation and GitHub draft PR setup.
- Defect posture: realistic and moderately subtle.

Exit gate:

- `demo/decisions.md` exists.
- The chosen skill location is explicit.
- The chosen PR mode is explicit.
- The five review branches are confirmed or revised.

## Phase 1: Clean Baseline

Purpose: make `main` the stable base for all fake PR branches.

Prerequisite: Phase 0 exit gate passed.

Agent should build:

- Verify the app still matches the intended IncidentHub domain.
- Tighten the top-level `README.md` if needed.
- Confirm the app runs and tests pass from a clean checkout.
- Avoid adding demo-specific defects to `main`.

Expected assets on `main`:

- `README.md`: short app overview, quickstart, and pointer to this implementation plan.
- `demo/implementation-plan.md`: this phased plan.
- `demo/branch-guide.md`: review branch ideas.
- `demo/prompts.md`: starting prompt library.
- `demo/facilitator-notes.md`: basic teaching notes.

Verification:

```bash
uv sync --group dev
uv run pytest
uv run ruff check .
```

Exit gate:

- Tests pass.
- Ruff passes.
- `main` has no intentional broken behavior.
- A new agent can read `README.md` and understand how to run the app.

## Phase 2: Codex Operating Agreement

Purpose: teach Codex how to work inside this repo before adding specialized review skills.

Prerequisite: Phase 1 exit gate passed.

Agent should build:

- `AGENTS.md` with standing instructions for working in IncidentHub.
- `.codex/config.toml` with project-scoped operating boundaries if Codex config is part of the demo.
- A short `demo/codex-operating-model.md` explaining the difference between repo docs, agent
  instructions, skills, and config.

`AGENTS.md` should include:

- Project purpose.
- Important commands.
- Review priorities: correctness, security, privacy, API contracts, tests, auditability.
- Testing expectations.
- Rules for keeping branches focused.
- Guidance to avoid broad refactors during review fixes.

Exit gate:

- `AGENTS.md` is concise enough to be useful during a live demo.
- Any config file is explained in plain English.
- `uv run pytest` and `uv run ruff check .` pass.

## Phase 3: Review Skills

Purpose: package repeatable code review workflows as project-local skills.

Prerequisite: Phase 2 exit gate passed.

Agent should build three skills:

- `incidenthub-pr-review`: first-pass PR review against `main`.
- `incidenthub-repro-test`: prove a finding with a focused failing pytest.
- `incidenthub-review-comment`: convert findings into human PR review comments.

Each skill should include:

- `SKILL.md` with valid frontmatter.
- Specific trigger scenarios.
- A short workflow.
- Expected output format.
- IncidentHub-specific review priorities.
- At least one realistic prompt example.

`incidenthub-pr-review` expected behavior:

- Inspect the diff and relevant surrounding code.
- Prioritize correctness, security, privacy, API contracts, and missing tests.
- Lead with findings, ordered by severity.
- Include concrete file references and user impact.
- Avoid broad style commentary unless it hides a real maintenance risk.

`incidenthub-repro-test` expected behavior:

- Pick one finding.
- Write a focused failing pytest that captures the intended behavior.
- Explain why the test fails before changing implementation code.
- Patch the smallest production-quality fix.
- Run the relevant tests.

`incidenthub-review-comment` expected behavior:

- Keep the comment concise and respectful.
- Explain impact, not just implementation detail.
- Include a suggested fix or test when useful.
- Avoid sounding like a generic checklist.

Exit gate:

- All three skills exist in the chosen skill location.
- Skill names are lowercase and hyphenated.
- Each skill can be invoked by name in a prompt.
- `uv run pytest` and `uv run ruff check .` pass.

## Phase 4: Demo Materials

Purpose: make the live workflow easy to run without improvising.

Prerequisite: Phase 3 exit gate passed.

Agent should build:

- `demo/pr-descriptions/01-reopen-incidents.md`
- `demo/pr-descriptions/02-private-incident-sharing.md`
- `demo/pr-descriptions/03-alert-webhook-retries.md`
- `demo/pr-descriptions/04-postmortem-export.md`
- `demo/pr-descriptions/05-dashboard-cards.md`
- `demo/expected-findings.md`
- Updates to `demo/prompts.md`
- Updates to `demo/facilitator-notes.md`

Each fake PR description should include:

- Product motivation.
- What changed.
- What reviewers should care about.
- Suggested Codex prompt.
- A note that the branch contains an intentional defect, without revealing it.

`demo/expected-findings.md` should include:

- The intended defect.
- Why it matters.
- A good repro test idea.
- The likely minimal fix.
- A human PR comment example.

Exit gate:

- Every planned branch has a matching fake PR description.
- The facilitator answer key is accurate but not required for attendees to run the demo.
- `uv run pytest` and `uv run ruff check .` pass.

## Phase 5: Branch `review/01-reopen-incidents`

Purpose: create a correctness and lifecycle review scenario.

Prerequisite: Phase 4 exit gate passed.

Agent should build:

- A branch from `main`: `review/01-reopen-incidents`.
- A believable feature that allows responders to reopen resolved incidents.
- One intentional defect around lifecycle behavior.

Intended finding:

- Reopen path skips audit/timeline behavior, mishandles `resolved_at`, or violates the incident
  lifecycle policy.

Branch requirements:

- The product change should look useful.
- The defect should be findable through code review.
- The branch should not contain the fix.
- Existing tests should pass before Codex writes a new repro test.

Exit gate:

- Branch exists and is based on `main`.
- Fake PR description matches the branch.
- The intended finding is documented in `demo/expected-findings.md`.
- Baseline tests pass before Codex writes a new repro test.

## Phase 6: Branch `review/02-private-incident-sharing`

Purpose: create an authorization and privacy review scenario.

Prerequisite: Phase 5 exit gate passed.

Agent should build:

- A branch from `main`: `review/02-private-incident-sharing`.
- A feature that allows private incidents to be shared between teams or users.
- One intentional defect that leaks private data.

Intended finding:

- Private incident data leaks through list, dashboard, postmortem, or sharing lookup behavior.

Exit gate:

- Branch exists and is based on `main`.
- It is independent from `review/01-reopen-incidents`.
- Fake PR description matches the branch.
- Intended privacy failure is documented in `demo/expected-findings.md`.

## Phase 7: Branch `review/03-alert-webhook-retries`

Purpose: create an idempotency review scenario.

Prerequisite: Phase 6 exit gate passed.

Agent should build:

- A branch from `main`: `review/03-alert-webhook-retries`.
- A feature that improves alert webhook retry handling.
- One intentional defect in duplicate detection.

Intended finding:

- Duplicate alert retries create multiple incidents because the idempotency key is incomplete,
  unstable, or scoped incorrectly.

Exit gate:

- Branch exists and is based on `main`.
- It is independent from the previous review branches.
- Fake PR description matches the branch.
- The duplicate-ingest repro idea is documented in `demo/expected-findings.md`.

## Phase 8: Branch `review/04-postmortem-export`

Purpose: create a privacy and publishing review scenario.

Prerequisite: Phase 7 exit gate passed.

Agent should build:

- A branch from `main`: `review/04-postmortem-export`.
- A feature that adds richer postmortem markdown or export behavior.
- One intentional defect that leaks non-public information.

Intended finding:

- Internal timeline notes, raw alert payload, customer identifiers, or sensitive operational details
  appear in publishable postmortem output.

Exit gate:

- Branch exists and is based on `main`.
- It is independent from the previous review branches.
- Fake PR description matches the branch.
- The leak and expected safe behavior are documented in `demo/expected-findings.md`.

## Phase 9: Branch `review/05-dashboard-cards`

Purpose: create a performance and aggregate privacy review scenario.

Prerequisite: Phase 8 exit gate passed.

Agent should build:

- A branch from `main`: `review/05-dashboard-cards`.
- A feature that adds dashboard summary cards or team-level aggregates.
- One intentional defect around visibility or inefficient data access.

Intended finding:

- Dashboard leaks private counts, ignores actor visibility, or introduces inefficient per-incident
  lookups that would not scale.

Exit gate:

- Branch exists and is based on `main`.
- It is independent from the previous review branches.
- Fake PR description matches the branch.
- The expected review finding is documented in `demo/expected-findings.md`.

## Phase 10: End-To-End Demo Rehearsal

Purpose: prove the repo works as a live demo instead of just a set of files.

Prerequisite: Phase 9 exit gate passed.

Agent should run:

```bash
git switch main
uv run pytest
uv run ruff check .
```

Then for each branch:

```bash
git switch review/01-reopen-incidents
git diff --stat main...HEAD
```

Agent should verify:

- Each branch diff is small enough to review live.
- Each branch has exactly one primary intended defect.
- The prompt library works with the branch.
- Codex can reasonably find the intended issue from code and PR description.
- The repro-test workflow can produce a focused test.
- The fix does not require broad unrelated refactoring.

Exit gate:

- The facilitator can run one complete review, repro, fix, and comment loop in the available time.
- Any flaky or confusing branches are simplified.
- `demo/facilitator-notes.md` reflects the actual working demo.

## Live Demo Flow

Use one branch for the main live walkthrough, then use one or two shorter branches if time allows.
The full session is one hour, with about 45 minutes of content and 15 minutes reserved for
questions.

1. Start on `main` and run `uv run pytest`.
2. Switch to a `review/*` branch.
3. Show the fake PR description from `demo/pr-descriptions/`.
4. Ask Codex CLI for a first-pass review against `main`.
5. Ask Codex to prove the highest-risk finding with a failing pytest.
6. Ask Codex to patch the issue.
7. Run `uv run pytest` and `uv run ruff check .`.
8. Use Codex app to rewrite the finding as a human PR review comment.
9. Close by showing how the skill captures this workflow for repeat use.

## Codex Suite Coverage

The demo should touch as much of the Codex workflow as is useful without becoming a product tour.

- Codex CLI: first-pass branch review, repro test, fix, verification.
- Codex app: review explanation, comment drafting, comparison of branches or PR context.
- Repo instructions: `AGENTS.md` as the standing working agreement.
- Project skills: reusable review workflows that can be invoked by name.
- Project config: `.codex/config.toml` for operating boundaries and approvals.
- Git branches: fake PRs that are safe and repeatable for live demos.
- Cloud agents: talk track only, as a way teams can run review work asynchronously.
- SDK/API automation: out of scope for this demo and saved for a later session.

## Open Questions To Answer Before Building

These are the questions that need sharp answers before the repo is polished.

Phase 0 answers are recorded in `demo/decisions.md`. Remaining questions for final rehearsal:

- Should the 45-minute content block cover one full branch plus two quick reviews, or one full
  branch plus deeper discussion of skills and operating boundaries?
- Should the demo include a before/after timing claim, for example "first pass in 5 minutes instead
  of 45"?
- What review standards should the skills encode from your actual organization: security, privacy,
  API compatibility, test philosophy, observability, performance, or all of these?
