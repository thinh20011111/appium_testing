import pytest
from utils.webdriver_factory import create_driver
from pages.calculator_page import CalculatorPage

@pytest.fixture
def driver():
    driver = create_driver()
    yield driver
    driver.quit()

def test_calculator_add(driver):
    calc = CalculatorPage(driver)
    result = calc.add(2, 3)
    assert result == "5"
