from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class CalculatorPage(BasePage):

    # Locators
    digit = lambda self, n: (AppiumBy.ACCESSIBILITY_ID, str(n))
    plus = (AppiumBy.ACCESSIBILITY_ID, "plus")
    equals = (AppiumBy.ACCESSIBILITY_ID, "equals")
    result = (AppiumBy.ID, "com.android.calculator2:id/formula")

    def add(self, a, b):
        self.click(self.digit(a))
        self.click(self.plus)
        self.click(self.digit(b))
        self.click(self.equals)
        return self.get_text(self.result)
