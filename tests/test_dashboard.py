from tests.conftest import auth


def test_dashboard_summary_is_scoped_to_actor_visibility(client):
    platform_response = client.get("/dashboard/summary", headers=auth(2))
    payments_response = client.get("/dashboard/summary", headers=auth(3))

    assert platform_response.status_code == 200
    assert payments_response.status_code == 200
    assert platform_response.json()["total"] == 2
    assert payments_response.json()["total"] == 1


def test_dashboard_summary_includes_operational_cards(client):
    response = client.get("/dashboard/summary", headers=auth(2))

    assert response.status_code == 200
    cards = response.json()["cards"]
    assert cards["active"] == 2
    assert cards["severe"] == 1
    assert cards["private"] == 1
    assert cards["teams_impacted"] == 2


def test_public_listing_can_exclude_private_incidents(client):
    response = client.get("/incidents?include_private=false", headers=auth(2))

    assert response.status_code == 200
    assert all(not incident["private"] for incident in response.json())
