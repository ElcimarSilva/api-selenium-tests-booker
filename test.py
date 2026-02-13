from core.driver_factory import create_driver, quit_driver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def main():
    driver = create_driver()
    try:
        print("Driver criado com sucesso!")

        driver.get('https://www.python.org')
        # element = wait_visible(driver, By.CSS_SELECTOR, ".python-logo", timeout=10)
        element = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR,  ".python-logo")))
        print("Elemento encontrado:", element.tag_name)
    finally:
        quit_driver(driver)
        print("Driver encerrado.")
if __name__ == "__main__":
    main()

