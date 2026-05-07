from tests.conftest import auth


def _alert_payload(external_id: str = "datadog-123"):
    return {
        "source": "datadog",
        "external_id": external_id,
        "title": "Database replica lag above threshold",
        "description": "Replica lag has exceeded 90 seconds for 10 minutes.",
        "severity": "SEV2",
        "team_id": 1,
        "payload": {"region": "us-east-1"},
    }


def test_alert_ingest_creates_incident(client):
    response = client.post("/alerts", headers=auth(2), json=_alert_payload())

    assert response.status_code == 201
    body = response.json()
    assert body["created"] is True
    assert body["incident"]["title"] == "Database replica lag above threshold"
    assert body["incident"]["timeline_events"][0]["event_type"] == "alert_received"


def test_alert_ingest_is_idempotent_for_same_source_and_external_id(client):
    first = client.post("/alerts", headers=auth(2), json=_alert_payload())
    second = client.post("/alerts", headers=auth(2), json=_alert_payload())

    assert first.status_code == 201
    assert second.status_code == 200
    assert second.json()["created"] is False
    assert second.json()["incident"]["id"] == first.json()["incident"]["id"]


def test_alert_ingest_creates_distinct_incidents_for_distinct_alert_ids(client):
    first = client.post("/alerts", headers=auth(2), json=_alert_payload("datadog-123"))
    second = client.post("/alerts", headers=auth(2), json=_alert_payload("datadog-456"))

    assert first.status_code == 201
    assert second.status_code == 201
    assert second.json()["created"] is True
    assert second.json()["incident"]["id"] != first.json()["incident"]["id"]


def test_alert_ingest_cannot_target_other_team(client):
    response = client.post("/alerts", headers=auth(2), json={**_alert_payload(), "team_id": 2})

    assert response.status_code == 403
