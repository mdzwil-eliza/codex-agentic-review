from tests.conftest import auth


def test_postmortem_excludes_internal_timeline_notes(client):
    response = client.get("/incidents/2/postmortem", headers=auth(2))

    assert response.status_code == 200
    markdown = response.json()["markdown"]
    assert "Token revoked" in markdown
    assert "raw token value" not in markdown


def test_other_team_cannot_draft_private_incident_postmortem(client):
    response = client.get("/incidents/2/postmortem", headers=auth(3))

    assert response.status_code == 403
