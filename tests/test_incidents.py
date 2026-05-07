from tests.conftest import auth


def test_responder_can_create_incident_for_own_team(client):
    response = client.post(
        "/incidents",
        headers=auth(2),
        json={
            "title": "API error rate above burn-rate threshold",
            "description": "The platform API is returning elevated 500s.",
            "severity": "SEV2",
            "private": True,
        },
    )

    assert response.status_code == 201
    body = response.json()
    assert body["team_id"] == 1
    assert body["status"] == "open"
    assert body["private"] is True
    assert body["timeline_events"][0]["event_type"] == "note"


def test_valid_status_transition_records_timeline_event(client):
    response = client.patch(
        "/incidents/1/status",
        headers=auth(3),
        json={"status": "mitigated", "message": "Rolled back the checkout deploy."},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "mitigated"
    assert any(
        event["event_type"] == "status_change"
        and event["message"] == "Rolled back the checkout deploy."
        for event in body["timeline_events"]
    )


def test_resolved_incident_can_be_reopened(client):
    resolved = client.patch(
        "/incidents/1/status",
        headers=auth(3),
        json={"status": "resolved", "message": "Latency returned to normal."},
    )
    assert resolved.status_code == 200

    reopened = client.patch(
        "/incidents/1/status",
        headers=auth(3),
        json={"status": "open", "message": "Actually this is still broken."},
    )
    assert reopened.status_code == 200
    assert reopened.json()["status"] == "open"


def test_add_internal_timeline_note(client):
    response = client.post(
        "/incidents/1/timeline",
        headers=auth(3),
        json={"message": "Customer account IDs attached in private notes.", "internal": True},
    )

    assert response.status_code == 201
    assert response.json()["internal"] is True
