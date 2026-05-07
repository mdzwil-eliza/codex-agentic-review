# Codex Operating Model

This demo uses four layers of repo context. Each layer answers a different question for the agent.

## Repo Docs

Examples: `README.md`, `demo/implementation-plan.md`, `demo/decisions.md`

Repo docs explain what the project is and how humans should understand it. They are useful for
orientation, onboarding, and demo facilitation.

In this repo, docs answer:

- What IncidentHub does.
- How to run tests and the API.
- What the demo is trying to teach.
- Which phase should be built next.

## Agent Instructions

Example: `AGENTS.md`

Agent instructions are the standing working agreement for the repo. They turn general project
context into default agent behavior.

In this repo, `AGENTS.md` tells Codex:

- Which commands matter.
- What to prioritize during code review.
- How to keep `main` clean.
- How to handle `review/*` branches.
- When to write repro tests and run verification.

## Skills

Examples:

- `skills/incidenthub-pr-review`
- `skills/incidenthub-repro-test`
- `skills/incidenthub-review-comment`

Skills are reusable workflows for specific tasks. They should be invoked by name when the task is
more specific than "work in this repo."

In this repo, skills teach Codex how to:

- Run a first-pass review of a fake PR branch.
- Prove a finding with a focused failing pytest.
- Convert a technical finding into a human PR review comment.

## Config

Example: `.codex/config.toml`

Config defines operating boundaries. It is not a replacement for instructions or skills; it sets
defaults for how much freedom the agent has while working.

In this repo, config demonstrates:

- Use approvals for sensitive actions.
- Keep work inside the workspace.
- Avoid network access by default.

## Demo Talk Track

Use this simple framing:

1. `README.md` tells Codex what the repo is.
2. `AGENTS.md` tells Codex how to behave in the repo.
3. Skills tell Codex how to perform repeatable review workflows.
4. Config defines what Codex is allowed to do by default.

The review branches then show why these layers matter: Codex can inspect a realistic change,
identify a risk, prove it with a test, patch it, and explain the review finding clearly.
