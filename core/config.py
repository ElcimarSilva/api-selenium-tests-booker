import os
from pathlib import Path

from dotenv import load_dotenv

# Sempre carrega .env a partir da raiz do projeto (não depende do cwd)
PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

BASE_URL: str = os.getenv("BASE_URL", "https://restful-booker.herokuapp.com")
API_BASE_URL: str = os.getenv("API_BASE_URL", BASE_URL)
UI_BASE_URL: str = os.getenv("UI_BASE_URL", BASE_URL)
DEFAULT_WAIT_TIMEOUT: int = int(os.getenv("DEFAULT_WAIT_TIMEOUT", "10"))
HEADLESS: bool = os.getenv("HEADLESS", "false").lower() == "true"

# Credenciais da API Restful Booker (evitar USERNAME/PASSWORD por conflito com variáveis do sistema)
BOOKER_USERNAME: str = os.getenv("BOOKER_USERNAME")
BOOKER_PASSWORD: str = os.getenv("BOOKER_PASSWORD")
