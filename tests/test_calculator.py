import time
import pytest

from ..utils.webdriver_factory import create_driver
from pages.calculator_page import CalculatorPage
from utils.listeners import take_screenshot
from utils.logger import logger


@pytest.fixture
def driver():
    driver = create_driver()
    logger.info("Driver started")
    yield driver
    logger.info("Driver quit")
    driver.quit()


def test_calculator_add(driver):
    calc = CalculatorPage(driver)

    try:
        logger.info("Start test: test_calculator_add")

        calc.click_number(2)
        calc.click_plus()
        calc.click_number(3)
        calc.click_equals()

        logger.info("Calculation 2 + 3 executed")
        time.sleep(1)

    except Exception:
        logger.error("Test failed, capturing screenshot")
        take_screenshot(driver, "test_calculator_add")
        raise
