# Expected Findings

This is the facilitator answer key for the IncidentHub agentic code review demo. It is intentionally
kept in the repo because attendees will not receive this repository.

Use this file for rehearsal and recovery. During the live demo, let Codex perform the first-pass
review before revealing the intended finding.

## `review/01-reopen-incidents`

Expected defect:

- Reopening a resolved incident fails to preserve the lifecycle invariant. The likely bug should be
  that the reopen path skips a status-change timeline event, skips audit logging, leaves
  `resolved_at` populated, or permits a transition that conflicts with the stated policy.

Why it matters:

- Incident lifecycle history drives postmortems and operational trust. A reopened incident without
  clear audit/timeline evidence makes it look continuously resolved or hides who reopened it.

Good repro test:

- Resolve incident `1`, reopen it as the same responder, then assert the response has `status:
  "open"`, `resolved_at` cleared, and a `status_change` timeline event with the reopen message.

Likely minimal fix:

- Route reopen behavior through the same status transition helper that records status-change
  timeline events and audit logs, and explicitly clear `resolved_at` when moving out of resolved.

Human review comment:

```markdown
**Finding:** Reopening a resolved incident needs to update the lifecycle metadata as well as the
status field.

If this path changes the incident back to `open` without clearing `resolved_at` and recording a
timeline/audit event, postmortems will show an incomplete history of who reopened the incident and
when. Could we add a regression test that resolves and reopens an incident, then assert the status,
`resolved_at`, and timeline event all reflect the reopen?
```

## `review/02-private-incident-sharing`

Expected defect:

- Private incident sharing is enforced on one read path but not all of them. The likely bug should
  leak private data through list results, dashboard aggregates, postmortem drafts, or a sharing
  lookup that bypasses `require_incident_view`.

Why it matters:

- Private incidents often contain customer impact, sensitive operational context, or security
  details. A partial sharing model can leak private information even when detail routes appear
  protected.

Good repro test:

- Create or use a private Platform incident, share it narrowly, and verify a non-shared Payments
  responder still cannot see it through `/incidents`, `/dashboard/summary`, and
  `/incidents/{id}/postmortem`.

Likely minimal fix:

- Centralize shared-incident visibility in the same authorization helper used by every read path,
  then ensure listing, dashboard, and postmortem code all use that helper.

Human review comment:

```markdown
**Finding:** The new sharing logic appears to protect one incident read path but not every private
incident surface.

That means a responder who is not explicitly shared could still learn about a private incident
through list, dashboard, or postmortem behavior. Could we route all private incident reads through
the same visibility check and add a test that proves a non-shared responder cannot see the incident
through each endpoint?
```

## `review/03-alert-webhook-retries`

Expected defect:

- Webhook retry dedupe uses an incomplete or unstable idempotency key. The likely bug should create
  duplicate incidents for the same provider retry when a volatile field changes, or dedupe
  unrelated alerts because team/source/external ID are not all included.

Why it matters:

- Duplicate incidents waste responder time and fragment the timeline. Over-broad dedupe can also
  hide real incidents from responders.

Good repro test:

- POST the same alert twice with the same `team_id`, `source`, and `external_id` but a changed
  payload field or timestamp. Assert the second response is `200`, `created` is `False`, and the
  incident ID matches the first response.

Likely minimal fix:

- Use a stable dedupe key that includes `team_id`, `source`, and `external_id`, and keep volatile
  payload fields out of the idempotency check.

Human review comment:

```markdown
**Finding:** Retry dedupe should be based on the provider's stable alert identity, not fields that
can change between webhook attempts.

If the provider retries with a different timestamp or payload detail, this branch can create a
second incident for the same alert. Could we add a retry test where only the payload changes and
make the ingest path dedupe on `team_id`, `source`, and `external_id`?
```

## `review/04-postmortem-export`

Expected defect:

- Richer postmortem export includes internal-only timeline notes, raw alert payloads, customer
  identifiers, tokens, or provider internals in publishable markdown.

Why it matters:

- Postmortems are often shared outside the incident team. Exporting raw internal notes or payloads
  can leak sensitive data to customers, leadership, or external systems.

Good repro test:

- Add an internal timeline note or alert payload containing a marker like `raw token value`, request
  the postmortem draft, and assert the marker is absent while public timeline content remains.

Likely minimal fix:

- Keep export generation on an explicit allowlist of publishable fields and continue filtering
  `TimelineEvent.internal` events from markdown output.

Human review comment:

```markdown
**Finding:** The richer postmortem export needs an explicit publishable-data boundary.

Including internal timeline notes or raw alert payload data in markdown can leak tokens, customer
identifiers, or operational details into a document that may be shared broadly. Could we keep the
export on an allowlist of public fields and add a test proving internal notes and sensitive payload
markers are excluded?
```

## `review/05-dashboard-cards`

Expected defect:

- Dashboard aggregates ignore actor visibility or perform inefficient per-incident lookups. The
  likely bug should leak private incident counts to other teams or compute cards from all incidents
  before applying privacy filters.

Why it matters:

- Aggregate counts can leak sensitive information even when titles and descriptions stay hidden.
  Inefficient dashboard queries also become expensive because dashboards are called frequently.

Good repro test:

- Request `/dashboard/summary` as Platform responder `2` and Payments responder `3`, then assert
  each user's totals and severe/open counts only include incidents visible to that actor.

Likely minimal fix:

- Build dashboard cards from the actor-scoped incident list, or push equivalent visibility
  predicates into the query before aggregation.

Human review comment:

```markdown
**Finding:** Dashboard cards must apply the same visibility rules as incident list/detail reads.

Even if the dashboard only returns counts, including private incidents from another team leaks that
something sensitive is happening. Could we add cross-team dashboard tests and compute the cards only
from incidents visible to the current actor?
```
