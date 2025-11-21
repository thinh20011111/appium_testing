import os
import time

def take_screenshot(driver, test_name):
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    filename = f"screenshots/{test_name}_{timestamp}.png"
    driver.save_screenshot(filename)
    print(f"[Screenshot saved]: {filename}")
