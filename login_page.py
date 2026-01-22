from selenium.webdriver.common.by import By
from utils.wait_utils import WaitUtils
from utils.logger import get_logger

logger = get_logger(__name__)

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_input = (By.ID, "username")
        self.password_input = (By.ID, "password")
        self.login_button = (By.ID, "loginBtn")
        self.error_message = (By.ID, "errorMsg")
        self.forgot_password_link = (By.LINK_TEXT, "Forgot Password?")

    def enter_username(self, username):
        logger.info(f"Entering username: {username}")
        element = WaitUtils.wait_for_element(self.driver, self.username_input)
        element.clear()
        element.send_keys(username)

    def enter_password(self, password):
        logger.info("Entering password")
        element = WaitUtils.wait_for_element(self.driver, self.password_input)
        element.clear()
        element.send_keys(password)

    def click_login(self):
        logger.info("Clicking login button")
        element = WaitUtils.wait_for_clickable(self.driver, self.login_button)
        element.click()

    def get_error_message(self):
        logger.info("Getting error message")
        element = WaitUtils.wait_for_element(self.driver, self.error_message)
        return element.text

    def click_forgot_password(self):
        logger.info("Clicking forgot password link")
        element = WaitUtils.wait_for_clickable(self.driver, self.forgot_password_link)
        element.click()