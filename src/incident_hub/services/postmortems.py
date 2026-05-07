import json

from incident_hub.models import Incident, IncidentStatus


def draft_postmortem(incident: Incident) -> str:
    status_note = (
        "This incident has been resolved."
        if incident.status == IncidentStatus.RESOLVED
        else "This incident is not resolved yet; treat this as a working draft."
    )
    visible_events = [event for event in incident.timeline_events if not event.internal]

    lines = [
        f"# Postmortem: {incident.title}",
        "",
        "## Summary",
        status_note,
        "",
        "## Incident Details",
        f"- Severity: {incident.severity.value}",
        f"- Status: {incident.status.value}",
        f"- Commander ID: {incident.commander_id or 'unassigned'}",
        "",
        "## Impact",
        incident.description or "Impact details have not been filled in yet.",
        "",
        "## Public Timeline",
    ]
    if visible_events:
        for event in visible_events:
            timestamp = event.created_at.isoformat()
            lines.append(f"- {timestamp} [{event.event_type.value}] {event.message}")
    else:
        lines.append("- No public timeline events recorded.")

    lines.extend(["", "## Alert Context"])
    if incident.alerts:
        for alert in incident.alerts:
            lines.extend(
                [
                    f"- Source: {alert.source}",
                    f"  External ID: {alert.external_id}",
                    f"  Severity: {alert.severity.value}",
                    f"  Payload: `{json.dumps(alert.payload, sort_keys=True)}`",
                ]
            )
    else:
        lines.append("- No alert provider context recorded.")

    lines.extend(
        [
            "",
            "## Follow-ups",
            "- Add concrete prevention and detection follow-ups before publishing.",
        ]
    )
    return "\n".join(lines)
