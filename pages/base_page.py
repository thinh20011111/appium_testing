class BasePage:

    def __init__(self, driver):
        self.driver = driver

    def click(self, locator_type, locator):
        self.driver.find_element(locator_type, locator).click()

    def input_text(self, locator_type, locator, text):
        self.driver.find_element(locator_type, locator).send_keys(text)

    def get_text(self, locator_type, locator):
        return self.driver.find_element(locator_type, locator).text
