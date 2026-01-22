import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import get_logger

logger = get_logger(__name__)

class TestForgotPasswordRealBrowser:
    """
    Selenium WebDriver automation test for Forgot Password functionality
    using real Chrome browser with enterprise QA best practices.
    """

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """Setup for each test method."""
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 15)  # Increased timeout for reliability
        logger.info("Test setup completed - Browser initialized")

    def test_forgot_password_valid_email(self):
        """
        Test Case: Validate forgot password functionality with valid email
        """
        logger.info("Starting forgot password test with valid email")

        # Navigate to forgot password page
        self.driver.get("http://localhost:5000/forgot_password")
        logger.info("Navigated to forgot password page")

        # Wait for page to load completely
        self.wait.until(EC.title_contains("Forgot Password"))

        # Locate email input with explicit wait
        email_input = self.wait.until(
            EC.presence_of_element_located((By.ID, "email"))
        )
        email_input.clear()
        email_input.send_keys("user@example.com")
        logger.info("Entered valid email")

        # Locate and click submit button
        submit_button = self.wait.until(
            EC.element_to_be_clickable((By.ID, "submitBtn"))
        )
        submit_button.click()
        logger.info("Submit button clicked")

        # Wait for success message
        message_element = self.wait.until(
            EC.presence_of_element_located((By.ID, "message"))
        )
        
        # Wait for specific success text
        self.wait.until(
            lambda driver: "Password reset link sent" in message_element.text
        )

        # Assert success message
        assert "Password reset link sent to registered email" in message_element.text
        logger.info("Success message validated")

    def test_forgot_password_empty_email(self):
        """
        Test Case: Validate forgot password functionality with empty email
        """
        logger.info("Starting forgot password test with empty email")

        self.driver.get("http://localhost:5000/forgot_password")
        self.wait.until(EC.title_contains("Forgot Password"))

        # Click submit without entering email
        submit_button = self.wait.until(
            EC.element_to_be_clickable((By.ID, "submitBtn"))
        )
        submit_button.click()
        logger.info("Submit button clicked with empty email")

        # Wait for error message
        message_element = self.wait.until(
            EC.presence_of_element_located((By.ID, "message"))
        )
        
        self.wait.until(
            lambda driver: "Please enter a valid email" in message_element.text
        )

        assert "Please enter a valid email" in message_element.text
        logger.info("Empty email error validated")

    def test_forgot_password_invalid_email(self):
        """
        Test Case: Validate forgot password functionality with invalid email
        """
        logger.info("Starting forgot password test with invalid email")

        self.driver.get("http://localhost:5000/forgot_password")
        self.wait.until(EC.title_contains("Forgot Password"))

        email_input = self.wait.until(
            EC.presence_of_element_located((By.ID, "email"))
        )
        email_input.clear()
        email_input.send_keys("invalidemail")
        logger.info("Entered invalid email")

        submit_button = self.wait.until(
            EC.element_to_be_clickable((By.ID, "submitBtn"))
        )
        submit_button.click()
        logger.info("Submit button clicked")

        message_element = self.wait.until(
            EC.presence_of_element_located((By.ID, "message"))
        )
        
        self.wait.until(
            lambda driver: "Invalid email format" in message_element.text
        )

        assert "Invalid email format" in message_element.text
        logger.info("Invalid email error validated")