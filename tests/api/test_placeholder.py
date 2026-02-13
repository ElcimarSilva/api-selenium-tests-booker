import pytest


@pytest.mark.api
def test_api_health(api_session, api_base_url: str):
    response = api_session.get(f"{api_base_url}/ping")
    assert response.status_code == 201
