import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options as ChromeOptions
from utils.config import Config
import logging

logger = logging.getLogger(__name__)

@pytest.fixture(scope="session")
def driver():
    """
    Stable Chrome WebDriver fixture for Selenium tests.
    Configured for Windows compatibility with webdriver-manager.
    """
    logger.info("Initializing Chrome WebDriver...")

    # Configure Chrome options for stability
    chrome_options = ChromeOptions()
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--disable-infobars")
    chrome_options.add_argument("--disable-plugins")
    chrome_options.add_argument("--disable-images")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-web-security")
    chrome_options.add_argument("--allow-running-insecure-content")

    # Initialize Chrome WebDriver with webdriver-manager
    try:
        chrome_service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=chrome_service, options=chrome_options)
        logger.info("Chrome WebDriver initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize Chrome WebDriver: {e}")
        raise

    # Set implicit wait for stability
    driver.implicitly_wait(10)

    # Navigate to base URL
    driver.get(Config.BASE_URL)
    logger.info(f"Navigated to base URL: {Config.BASE_URL}")

    yield driver

    # Cleanup
    try:
        driver.quit()
        logger.info("Chrome WebDriver closed successfully")
    except Exception as e:
        logger.warning(f"Error closing WebDriver: {e}")
