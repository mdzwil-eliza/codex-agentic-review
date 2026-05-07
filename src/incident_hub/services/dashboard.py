from collections import Counter

from incident_hub.models import Incident, IncidentStatus, Severity


def summarize_incidents(incidents: list[Incident]) -> dict:
    by_status = Counter(incident.status for incident in incidents)
    by_team = Counter(incident.team.slug for incident in incidents)
    return {
        "total": len(incidents),
        "open": by_status[IncidentStatus.OPEN],
        "mitigated": by_status[IncidentStatus.MITIGATED],
        "resolved": by_status[IncidentStatus.RESOLVED],
        "sev1_open": sum(
            1
            for incident in incidents
            if incident.severity == Severity.SEV1 and incident.status == IncidentStatus.OPEN
        ),
        "by_team": dict(sorted(by_team.items())),
    }
