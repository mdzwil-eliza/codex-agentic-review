# Agentic Code Review Decisions

This file records the Phase 0 decisions for building the IncidentHub agentic code review demo.
Later phases should treat these decisions as the current source of truth unless the facilitator
updates this file.

## Current Demo Positioning

This repo is a facilitator-led follow-on to `codex-foundations`. The foundations demo teaches how
repo context, instructions, skills, and config improve agent performance. This demo teaches how to
turn those building blocks into a repeatable first-pass code review workflow.

Primary audience:

- Software engineers who already understand pull requests and code review.
- Backend or full-stack engineers comfortable reading Python APIs and tests.
- Engineering leaders may attend, but the demo should stay concrete and technical.

Primary promise:

> Codex can automate a serious first pass of code review, prove findings with tests, and help
> engineers spend more time on judgment instead of repetitive review mechanics.

## Decision 1: Demo Mode

Decision: build this as a facilitator-led live demo for a one-hour session, with about 45 minutes
of content and 15 minutes reserved for questions.

Rationale:

- The repo needs to be reliable under live demo conditions.
- Local branch review is faster than coordinating every attendee's GitHub setup.
- The repo will not be shared with attendees, so facilitator-facing material can stay in the repo.

Implication for later phases:

- `demo/facilitator-notes.md` should be optimized for a presenter.
- `demo/prompts.md` should include copy/paste prompts that work live.
- Branches should be small enough to review in front of a room.
- The main walkthrough should fit comfortably inside the 45-minute content block.

## Decision 2: Required Codex Surfaces

Decision: the required live surfaces are Codex CLI, Codex app, repo instructions, project skills,
project config, and Git branches.

Required live coverage:

- Codex CLI: first-pass branch review, repro test, patch, and verification.
- Codex app: explanation and human PR review comment drafting.
- Repo instructions: `AGENTS.md` as the standing working agreement.
- Project skills: repeatable code review workflows.
- Project config: `.codex/config.toml` as the operating boundary layer.
- Git branches: fake PRs that can be reviewed against `main`.

Optional or talk-track coverage:

- Cloud agents: mention as a way to run review work asynchronously, but do not block the demo on it.
- SDK/API automation: save for a later demo.

Implication for later phases:

- Build only the live local workflow in this repo.
- Include cloud agents in the talk track, not as a build requirement.
- Do not add SDK or API automation to this demo.

## Decision 3: PR Mode

Decision: review branches stay local for this demo. Do not build a GitHub draft PR phase.

Rationale:

- Local branches are safer for live demos.
- Local review keeps the focus on agentic review behavior rather than GitHub setup.
- The available time is better spent on the agentic review loop than on remote PR mechanics.

Implication for later phases:

- Every `review/*` branch must be independently based on `main`.
- `demo/pr-descriptions/*.md` will stand in for PR descriptions during local demos.
- Do not add a phase that pushes branches or opens draft PRs.

## Decision 4: Skill Location

Decision: create skills under `skills/` for the core demo.

Rationale:

- This matches the `codex-foundations` progression and keeps the follow-on story consistent.
- The skills are demo artifacts that should travel with the repo.
- The audience takeaway is "teams can package repeatable review workflows with the codebase."

Important note:

- If the demo needs Cursor-native project skill discovery, add `.cursor/skills/` wrappers later.
- Do not maintain two full copies of the same skill content unless the demo explicitly requires it.

Implication for later phases:

- Phase 3 should create `skills/incidenthub-pr-review/`, `skills/incidenthub-repro-test/`,
  and `skills/incidenthub-review-comment/`.

## Decision 5: Branch Set

Decision: build five core fake PR branches.

Confirmed branches:

| Branch | Fake PR | Primary Review Lesson |
| --- | --- | --- |
| `review/01-reopen-incidents` | Allow responders to reopen resolved incidents | Correctness and lifecycle policy |
| `review/02-private-incident-sharing` | Add private incident sharing between teams | Authorization and privacy |
| `review/03-alert-webhook-retries` | Improve alert webhook retry handling | Idempotency |
| `review/04-postmortem-export` | Add richer postmortem export markdown | Privacy in publishable output |
| `review/05-dashboard-cards` | Add dashboard summary cards | Aggregate privacy and performance |

Implication for later phases:

- Do not build more branches until these five are polished.
- Each branch should contain one primary intentional defect.
- Each branch should have a matching fake PR description and expected finding.

## Decision 6: Defect Subtlety

Decision: defects should be realistic and moderately subtle, not puzzle-like.

Rationale:

- The audience is software engineers, so the examples should feel like real review misses.
- The goal is not to trick Codex or the audience with obscure syntax.
- Each defect should be explainable in plain English once found.

Implication for later phases:

- Prefer authz, privacy, lifecycle, idempotency, and aggregate-query issues.
- Avoid toy bugs like misspelled variables or obviously failing tests.
- Avoid defects that require deep domain knowledge not present in the repo.

## Decision 7: Test Posture On Review Branches

Decision: the five core review branches should generally pass existing tests before Codex writes a
new repro test.

Rationale:

- This better represents real PRs where CI can pass while review still matters.
- It lets the demo show Codex adding a missing test that captures the intended behavior.
- CI triage is out of scope for this demo.

Implication for later phases:

- Do not intentionally break existing tests on the five core branches.
- Do not add a separate CI triage branch or skill for this demo.

## Decision 8: Facilitator Answer Key

Decision: keep `demo/expected-findings.md` in the repo, but treat it as facilitator-facing.

Rationale:

- The facilitator needs a stable answer key for rehearsal and recovery.
- The live demo works better when the audience sees Codex discover the issue before the answer is
  revealed.
- The repo is not being shared with attendees, so the answer key does not need to be hidden or
  removed for distribution.

Implication for later phases:

- `demo/expected-findings.md` should be clear and accurate.
- `demo/pr-descriptions/*.md` should not reveal the intentional defect.

## Decision 9: Security And Privacy Examples

Decision: intentional security and privacy defects are allowed when they are realistic and bounded.

Rationale:

- Agentic review is most compelling when it catches issues humans care about.
- IncidentHub's domain naturally supports private incident data, postmortems, audit logs, and
  alert payloads.

Implication for later phases:

- Prefer realistic privacy leaks, authz mistakes, and unsafe publishing behavior.
- Avoid adding exploit-heavy payloads unless they directly serve the lesson.

## Phase 0 Exit Gate

Status: passed with current decisions.

- `demo/decisions.md` exists.
- Skill location is explicit: `skills/`.
- PR mode is explicit: local branches only.
- The five review branches are confirmed.

## Remaining Confirmation

The major Phase 0 questions are answered. Before final rehearsal, confirm whether the 45-minute
content block should include one full branch walkthrough plus two quick reviews, or one full branch
walkthrough plus a deeper discussion of skills and operating boundaries.
