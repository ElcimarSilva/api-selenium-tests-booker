import pytest

from core.config import BOOKER_PASSWORD, BOOKER_USERNAME


@pytest.fixture
def auth_token(api_session, api_base_url: str) -> str | None:
    """Obtém token de autenticação via POST /auth para uso em testes que exigem login."""
    payload = {"username": BOOKER_USERNAME, "password": BOOKER_PASSWORD}
    response = api_session.post(f"{api_base_url}/auth", json=payload)
    if response.status_code != 200:
        return None
    data = response.json()
    return data.get("token")
