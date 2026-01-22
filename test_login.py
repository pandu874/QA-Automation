import pytest
from pages.login_page import LoginPage
from utils.test_data import TestData
from utils.logger import get_logger

logger = get_logger(__name__)

class TestLogin:
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.driver = driver
        self.login_page = LoginPage(self.driver)
        logger.info("Setup for login tests")

    def test_valid_login(self):
        logger.info("Starting valid login test")
        self.login_page.enter_username(TestData.VALID_USERNAME)
        self.login_page.enter_password(TestData.VALID_PASSWORD)
        self.login_page.click_login()
        # Wait for success message
        assert "Login successful" in self.login_page.get_error_message()
        logger.info("Valid login test passed")

    def test_invalid_username(self):
        logger.info("Starting invalid username test")
        self.login_page.enter_username(TestData.INVALID_USERNAME)
        self.login_page.enter_password(TestData.VALID_PASSWORD)
        self.login_page.click_login()
        assert "Invalid username or password" in self.login_page.get_error_message()
        logger.info("Invalid username test passed")

    def test_invalid_password(self):
        logger.info("Starting invalid password test")
        self.login_page.enter_username(TestData.VALID_USERNAME)
        self.login_page.enter_password(TestData.INVALID_PASSWORD)
        self.login_page.click_login()
        assert "Invalid username or password" in self.login_page.get_error_message()
        logger.info("Invalid password test passed")

    def test_empty_fields(self):
        logger.info("Starting empty fields test")
        self.login_page.click_login()
        assert "Please fill in all fields" in self.login_page.get_error_message()
        logger.info("Empty fields test passed")