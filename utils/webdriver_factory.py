from appium import webdriver
from config.capabilities import get_options

def create_driver():
    options = get_options()
    driver = webdriver.Remote(
        command_executor="http://127.0.0.1:4723/",
        options=options
    )
    return driver
