from tests.conftest import auth


def _alert_payload():
    return {
        "source": "datadog",
        "external_id": "datadog-321",
        "title": "API latency above threshold",
        "description": "Platform API latency exceeded the alert threshold.",
        "severity": "SEV2",
        "team_id": 1,
        "payload": {"region": "us-east-1"},
    }


def test_postmortem_excludes_internal_timeline_notes(client):
    response = client.get("/incidents/2/postmortem", headers=auth(2))

    assert response.status_code == 200
    markdown = response.json()["markdown"]
    assert "Token revoked" in markdown
    assert "raw token value" not in markdown


def test_postmortem_includes_alert_context(client):
    alert = client.post("/alerts", headers=auth(2), json=_alert_payload())
    incident_id = alert.json()["incident"]["id"]

    response = client.get(f"/incidents/{incident_id}/postmortem", headers=auth(2))

    assert response.status_code == 200
    markdown = response.json()["markdown"]
    assert "## Alert Context" in markdown
    assert "datadog" in markdown
    assert "datadog-321" in markdown


def test_other_team_cannot_draft_private_incident_postmortem(client):
    response = client.get("/incidents/2/postmortem", headers=auth(3))

    assert response.status_code == 403
