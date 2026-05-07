from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from incident_hub.api import create_app
from incident_hub.config import Settings


@pytest.fixture
def client(tmp_path) -> Iterator[TestClient]:
    db_path = tmp_path / "incident_hub_test.db"
    app = create_app(Settings(database_url=f"sqlite:///{db_path}", seed_demo_data=True))
    with TestClient(app) as test_client:
        yield test_client


def auth(user_id: int) -> dict[str, str]:
    return {"X-User-Id": str(user_id)}
