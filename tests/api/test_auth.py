import pytest

from core.config import BOOKER_PASSWORD, BOOKER_USERNAME


@pytest.mark.api
def test_auth_success(api_session, api_base_url: str):
    """Autenticação com credenciais válidas retorna status 200 e um token."""
    payload = {"username": BOOKER_USERNAME, "password": BOOKER_PASSWORD}
    response = api_session.post(f"{api_base_url}/auth", json=payload)

    assert response.status_code == 200
    data = response.json()
    assert "token" in data
    assert isinstance(data["token"], str)
    assert len(data["token"]) > 0


@pytest.mark.api
def test_auth_invalid_credentials(api_session, api_base_url: str):
    """Autenticação com credenciais inválidas retorna erro (bad credentials)."""
    payload = {"username": "admin", "password": "senha_errada"}
    response = api_session.post(f"{api_base_url}/auth", json=payload)

    assert response.status_code == 200
    data = response.json()
    # A API Restful Booker retorna {"reason": "Bad credentials"} em caso de falha
    assert "reason" in data
    assert "Bad credentials" in data["reason"]


@pytest.mark.api
def test_auth_missing_username(api_session, api_base_url: str):
    """Requisição sem username retorna erro."""
    payload = {"password": BOOKER_PASSWORD}
    response = api_session.post(f"{api_base_url}/auth", json=payload)

    # A API pode retornar 200 com reason ou 4xx
    assert response.status_code in (200, 400, 422)
    if response.status_code == 200:
        data = response.json()
        assert "reason" in data or "token" not in data


@pytest.mark.api
def test_auth_missing_password(api_session, api_base_url: str):
    """Requisição sem password retorna erro."""
    payload = {"username": "admin"}
    response = api_session.post(f"{api_base_url}/auth", json=payload)

    assert response.status_code in (200, 400, 422)
    if response.status_code == 200:
        data = response.json()
        assert "reason" in data or "token" not in data
