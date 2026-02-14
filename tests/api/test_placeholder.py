import pytest


# Marker: `@pytest.mark.api`
# - `pytest.mark` é o acesso a marcadores (markers) do pytest.
# - `api` aqui é um marcador arbitrário usado para agrupar testes de API.
#   Você pode executar apenas esses testes com `pytest -m api`.
# - Marcadores personalizados podem ser registrados no arquivo `pytest.ini`
#   para evitar avisos do pytest quando usados.
@pytest.mark.api
def test_api_health(api_session, api_base_url: str):
    # `api_session` e `api_base_url` são fixtures do pytest.
    # - `api_session` é uma fixture que retorna um `requests.Session` configurado
    #   (veja `tests/conftest.py`).
    # - `api_base_url` é uma fixture que fornece a URL base da API (veja `tests/conftest.py`).
    # O pytest injeta automaticamente essas fixtures como argumentos da função.

    # `.get` é um método do objeto `requests.Session` (ou `requests`), usado para
    # realizar uma requisição HTTP GET.
    # - Aqui construímos a URL completa com `f"{api_base_url}/ping"` e chamamos
    #   `api_session.get(...)` para enviar a requisição.
    # - O retorno `response` é um objeto `requests.Response` que contém o
    #   `status_code`, corpo (`.text` / `.json()`), headers, etc.
    response = api_session.get(f"{api_base_url}/ping")
    assert response.status_code == 201
