import pytest

from core.driver_factory import create_driver


@pytest.mark.ui
def test_driver_opens(driver):
    driver.get("https://restful-booker.herokuapp.com")
    assert "Restful Booker" in driver.title or "Booker" in driver.title
