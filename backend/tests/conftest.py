import pytest
from fastapi.testclient import TestClient

from app.main import create_app
from app.store import store


@pytest.fixture()
def client() -> TestClient:
    store.clear()
    app = create_app()
    with TestClient(app) as test_client:
        yield test_client
    store.clear()
