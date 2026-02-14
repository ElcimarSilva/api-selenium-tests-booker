"""
Configurações centralizadas do projeto.
Use variáveis de ambiente (.env) para dados sensíveis (usuário, senha).
No Windows: pode criar .env na raiz ou definir variáveis no sistema.
"""
import os
from pathlib import Path

try:
    from dotenv import load_dotenv
    PROJECT_ROOT = Path(__file__).resolve().parent.parent
    load_dotenv(PROJECT_ROOT / ".env")
except ImportError:
    PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Caminho da raiz do projeto (útil para abrir arquivos locais como formulario.html)

# Navegador padrão: "chrome" ou "firefox"
BROWSER = os.getenv("SELENIUM_BROWSER", "chrome")

# Modo headless (sem abrir janela). No Windows: "true" ou "false"
HEADLESS = os.getenv("SELENIUM_HEADLESS", "false").lower() == "true"

# Tempo padrão de espera (segundos)
DEFAULT_WAIT = int(os.getenv("SELENIUM_DEFAULT_WAIT", "10"))

