import pytest


@pytest.fixture
def auth_token(api_session, api_base_url: str) -> str | None:
    return None
