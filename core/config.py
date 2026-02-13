import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

BASE_URL: str = os.getenv("BASE_URL", "https://restful-booker.herokuapp.com")
API_BASE_URL: str = os.getenv("API_BASE_URL", BASE_URL)
UI_BASE_URL: str = os.getenv("UI_BASE_URL", BASE_URL)
DEFAULT_WAIT_TIMEOUT: int = int(os.getenv("DEFAULT_WAIT_TIMEOUT", "10"))
HEADLESS: bool = os.getenv("HEADLESS", "false").lower() == "true"
