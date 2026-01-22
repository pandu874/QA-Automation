from selenium.webdriver.common.by import By
from utils.wait_utils import WaitUtils
from utils.logger import get_logger

logger = get_logger(__name__)

class ForgotPasswordPage:
    def __init__(self, driver):
        self.driver = driver
        self.email_input = (By.ID, "email")
        self.submit_button = (By.ID, "submitBtn")
        self.message = (By.ID, "message")
        self.back_to_login_link = (By.LINK_TEXT, "Back to Login")

    def enter_email(self, email):
        logger.info(f"Entering email: {email}")
        element = WaitUtils.wait_for_element(self.driver, self.email_input)
        element.clear()
        element.send_keys(email)

    def click_submit(self):
        logger.info("Clicking submit button")
        element = WaitUtils.wait_for_clickable(self.driver, self.submit_button)
        element.click()

    def get_message(self):
        logger.info("Getting message")
        element = WaitUtils.wait_for_element(self.driver, self.message)
        return element.text

    def click_back_to_login(self):
        logger.info("Clicking back to login link")
        element = WaitUtils.wait_for_clickable(self.driver, self.back_to_login_link)
        element.click()