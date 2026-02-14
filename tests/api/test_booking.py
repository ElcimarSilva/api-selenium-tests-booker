import pytest


@pytest.mark.api
def test_get_booking_by_id_success(api_session, api_base_url: str):
    """GET /booking/1 retorna status 200 e dados da reserva com estrutura esperada."""
    response = api_session.get(f"{api_base_url}/booking/1")

    assert response.status_code == 200
    data = response.json()

    # Campos obrigatórios da reserva (Restful Booker)
    assert "firstname" in data
    assert "lastname" in data
    assert "totalprice" in data
    assert "depositpaid" in data
    assert "bookingdates" in data

    assert isinstance(data["firstname"], str)
    assert isinstance(data["lastname"], str)
    assert isinstance(data["totalprice"], (int, float))
    assert isinstance(data["depositpaid"], bool)

    booking_dates = data["bookingdates"]
    assert "checkin" in booking_dates
    assert "checkout" in booking_dates
    assert isinstance(booking_dates["checkin"], str)
    assert isinstance(booking_dates["checkout"], str)


@pytest.mark.api
def test_get_booking_by_id_not_found(api_session, api_base_url: str):
    """GET /booking com id inexistente retorna 404."""
    # ID alto o suficiente para não existir (a API costuma ter poucas reservas)
    response = api_session.get(f"{api_base_url}/booking/999999999")

    assert response.status_code == 404


@pytest.mark.api
def test_get_booking_by_id_invalid_id(api_session, api_base_url: str):
    """GET /booking com id inválido (ex.: zero ou negativo) retorna 404 ou 405."""
    response = api_session.get(f"{api_base_url}/booking/0")

    # A API pode retornar 404 (Not Found) ou 405 (Method Not Allowed) para id inválido
    assert response.status_code in (404, 405)


@pytest.mark.api
def test_get_booking_content_type_json(api_session, api_base_url: str):
    """Resposta de GET /booking/:id deve ser application/json."""
    response = api_session.get(f"{api_base_url}/booking/1")

    assert response.status_code == 200
    content_type = response.headers.get("Content-Type", "").lower()
    assert "application/json" in content_type
