import pytest

from core.driver_factory import create_driver


@pytest.fixture
def driver():
    d = create_driver()
    yield d
    d.quit()
