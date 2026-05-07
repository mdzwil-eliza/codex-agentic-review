from tests.conftest import auth


def test_missing_user_header_is_rejected(client):
    response = client.get("/incidents")
    assert response.status_code == 401


def test_private_incident_is_hidden_from_other_team(client):
    response = client.get("/incidents/2", headers=auth(3))
    assert response.status_code == 403


def test_private_incident_can_be_shared_with_another_team(client):
    share = client.post(
        "/incidents/2/shares",
        headers=auth(2),
        json={"team_id": 2, "note": "Payments needs context for the checkout impact."},
    )
    assert share.status_code == 201
    assert share.json()["incident_id"] == 2
    assert share.json()["team_id"] == 2

    response = client.get("/incidents/2", headers=auth(3))
    assert response.status_code == 200
    assert response.json()["private"] is True


def test_admin_can_view_private_incident(client):
    response = client.get("/incidents/2", headers=auth(1))
    assert response.status_code == 200
    assert response.json()["private"] is True


def test_observer_cannot_create_incident(client):
    response = client.post(
        "/incidents",
        headers=auth(4),
        json={
            "title": "Cache errors above threshold",
            "severity": "SEV3",
            "description": "A read-through cache is returning intermittent errors.",
        },
    )
    assert response.status_code == 403


def test_responder_cannot_create_incident_for_another_team(client):
    response = client.post(
        "/incidents",
        headers=auth(2),
        json={
            "title": "Payment auth failures",
            "severity": "SEV2",
            "team_id": 2,
        },
    )
    assert response.status_code == 403
