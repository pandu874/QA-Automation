from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class WaitUtils:
    @staticmethod
    def wait_for_element(driver, locator, timeout=10):
        return WebDriverWait(driver, timeout).until(EC.presence_of_element_located(locator))

    @staticmethod
    def wait_for_clickable(driver, locator, timeout=10):
        return WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(locator))

    @staticmethod
    def wait_for_text(driver, locator, text, timeout=10):
        WebDriverWait(driver, timeout).until(EC.text_to_be_present_in_element(locator, text))