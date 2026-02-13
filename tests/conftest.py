import pytest
import requests

from core.config import API_BASE_URL


@pytest.fixture(scope="session")
def api_base_url() -> str:
    return API_BASE_URL.rstrip("/")


@pytest.fixture
def api_session(api_base_url: str) -> requests.Session:
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json", "Accept": "application/json"})
    return session
