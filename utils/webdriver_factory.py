from appium import webdriver
from config.capabilities import capabilities

def create_driver():
    driver = webdriver.Remote(
        command_executor="http://127.0.0.1:4723/wd/hub",
        desired_capabilities=capabilities
    )
    driver.implicitly_wait(10)
    return driver
