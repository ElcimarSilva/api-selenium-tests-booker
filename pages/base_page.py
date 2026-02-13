from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from core.config import DEFAULT_WAIT_TIMEOUT, UI_BASE_URL


class BasePage:
    def __init__(self, driver: webdriver.Chrome, path: str = "") -> None:
        self.driver = driver
        self.base_url = UI_BASE_URL
        self.path = path
        self.wait = WebDriverWait(driver, DEFAULT_WAIT_TIMEOUT)

    def open(self) -> "BasePage":
        self.driver.get(f"{self.base_url}{self.path}")
        return self

    def find_by_css(self, selector: str):
        return self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, selector)))

    def find_clickable_by_css(self, selector: str):
        return self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, selector)))

    def find_visible_by_css(self, selector: str):
        return self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, selector)))
