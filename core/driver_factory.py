"""
Gerenciamento do WebDriver (Chrome/Firefox).
Centraliza a criação do driver para todo o projeto.
No Windows: webdriver-manager baixa o chromedriver/geckodriver automaticamente.
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.firefox.options import Options as FirefoxOptions

try:
    from webdriver_manager.chrome import ChromeDriverManager
    from webdriver_manager.firefox import GeckoDriverManager
except ImportError:
    ChromeDriverManager = None
    GeckoDriverManager = None

from core.settings import BROWSER, HEADLESS


def create_driver(browser=None, headless=None):
    """
    Cria e retorna uma instância do WebDriver.

    Args:
        browser: "chrome" ou "firefox". Se None, usa config.settings.BROWSER.
        headless: Se True, abre o navegador em modo invisível. Se None, usa settings.HEADLESS.

    Returns:
        WebDriver configurado.
    """
    browser = browser or BROWSER
    headless = headless if headless is not None else HEADLESS

    if browser.lower() == "chrome":
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        if ChromeDriverManager:
            service = ChromeService(ChromeDriverManager().install())
            return webdriver.Chrome(service=service, options=options)
        return webdriver.Chrome(options=options)

    elif browser.lower() == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("--headless")

        if GeckoDriverManager:
            service = FirefoxService(GeckoDriverManager().install())
            return webdriver.Firefox(service=service, options=options)
        return webdriver.Firefox(options=options)

    else:
        raise ValueError(f"Navegador não suportado: {browser}. Use 'chrome' ou 'firefox'.")


def quit_driver(driver):
    """Encerra o driver e libera recursos. Sempre use em finally ou context manager."""
    if driver:
        driver.quit()
