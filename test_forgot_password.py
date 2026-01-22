import pytest
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from utils.test_data import TestData
from utils.logger import get_logger

logger = get_logger(__name__)

class TestForgotPassword:
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.driver = driver
        self.login_page = LoginPage(self.driver)
        self.forgot_page = ForgotPasswordPage(self.driver)
        logger.info("Setup for forgot password tests")

    def test_valid_email(self):
        logger.info("Starting valid email test")
        self.login_page.click_forgot_password()
        self.forgot_page.enter_email(TestData.VALID_EMAIL)
        self.forgot_page.click_submit()
        assert "Password reset link sent to registered email" in self.forgot_page.get_message()
        logger.info("Valid email test passed")

    def test_invalid_email(self):
        logger.info("Starting invalid email test")
        self.login_page.click_forgot_password()
        self.forgot_page.enter_email(TestData.INVALID_EMAIL)
        self.forgot_page.click_submit()
        assert "Invalid email format" in self.forgot_page.get_message()
        logger.info("Invalid email test passed")

    def test_empty_email(self):
        logger.info("Starting empty email test")
        self.login_page.click_forgot_password()
        self.forgot_page.click_submit()
        assert "Please enter a valid email" in self.forgot_page.get_message()
        logger.info("Empty email test passed")