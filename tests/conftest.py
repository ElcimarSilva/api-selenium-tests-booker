import pytest
import requests

# Garante que .env seja carregado antes de qualquer fixture (config faz load_dotenv na importação)
from core.config import API_BASE_URL


@pytest.fixture(scope="session")
def api_base_url() -> str:
    # Fixture que fornece a URL base da API para os testes.
    # - `scope="session"` significa que o valor é criado uma vez por sessão de teste.
    # - Pode ser injetada em qualquer função de teste pedindo o parâmetro `api_base_url`.
    return API_BASE_URL.rstrip("/") # Remove barra final se houver


@pytest.fixture
def api_session(api_base_url: str) -> requests.Session:
    # Fixture que cria e retorna um `requests.Session` configurado.
    # - Recebe `api_base_url` como dependência (pytest resolve e injeta automaticamente).
    # - Tests que declaram `api_session` como argumento receberão esse objeto.
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json", "Accept": "application/json"})
    return session
