from pages.base_page import BasePage

class CalculatorPage(BasePage):

    def click_number(self, number):
        self.click("accessibility id", str(number))

    def click_plus(self):
        self.click("accessibility id", "plus")

    def click_equals(self):
        self.click("accessibility id", "equals")
