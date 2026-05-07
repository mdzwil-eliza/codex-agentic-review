---
name: incidenthub-review-comment
description: Convert IncidentHub review findings into concise human pull request review comments. Use when asked to explain a finding for a senior backend engineer, draft PR feedback, or turn a technical bug into review language.
disable-model-invocation: true
---

# IncidentHub Review Comment

Use this skill to turn a technical review finding into a clear PR comment.

## Workflow

1. Identify the exact behavior that is wrong.
2. Explain the impact in product or operator terms.
3. Point to the code path or API behavior that creates the risk.
4. Suggest a focused fix or missing test.
5. Keep the tone direct, respectful, and reviewer-like.

## Comment Style

- Lead with the issue, not praise or filler.
- Explain why it matters for incident responders, admins, observers, or downstream consumers.
- Use concrete behavior: who can do what, which endpoint leaks data, which retry duplicates work.
- Prefer "Could we..." or "This looks like..." when intent is ambiguous.
- Avoid generic checklist language.
- Avoid rewriting the whole patch in the comment.

## Output Format

```markdown
**Finding:** One-sentence summary.

This can happen when ... The impact is ...

Could we add/update a test that proves ... and adjust ... so ...?
```

If the comment should be blocking, say so in one sentence after the comment.

## Example Prompt

```text
Use the IncidentHub review-comment skill to turn this finding into a GitHub PR review comment for a
senior backend engineer.
```
