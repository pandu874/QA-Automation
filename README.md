# HCLTech QA Automation Project: Authentication Web App Testing

## Project Description

This project demonstrates a complete end-to-end QA automation framework for testing an enterprise-level authentication web application. It includes a sample Flask-based authentication web app and a comprehensive Selenium + Pytest automation suite following HCLTech QA best practices.

## Technologies Used

### Web Application
- **Backend**: Python Flask
- **Frontend**: HTML, CSS, JavaScript
- **Authentication**: Hardcoded credentials (admin/admin123)

### Automation Framework
- **Language**: Python
- **Testing Framework**: Pytest
- **Browser Automation**: Selenium WebDriver
- **Reporting**: Pytest-HTML
- **Driver Management**: WebDriver Manager
- **Logging**: Python Logging Module

## Project Structure

```
.
├── webapp/                          # Flask authentication application
│   ├── app.py                       # Main Flask application
│   ├── templates/                   # HTML templates
│   │   ├── login.html
│   │   └── forgot_password.html
│   └── static/                      # CSS and JavaScript files
│       ├── style.css
│       └── script.js
├── automation/                      # QA automation framework
│   ├── tests/                       # Test cases
│   │   ├── test_login.py
│   │   └── test_forgot_password.py
│   ├── pages/                       # Page Object Model classes
│   │   ├── login_page.py
│   │   └── forgot_password_page.py
│   ├── utils/                       # Utility modules
│   │   ├── config.py                # Configuration settings
│   │   ├── logger.py                # Logging utilities
│   │   ├── test_data.py             # Test data constants
│   │   └── wait_utils.py            # WebDriver wait utilities
│   ├── conftest.py                  # Pytest fixtures
│   ├── pytest.ini                   # Pytest configuration
│   └── requirements.txt             # Python dependencies
└── README.md                        # This file
```

## Setup Instructions

### Prerequisites
- Python 3.8 or higher
- Google Chrome browser
- Git (optional)

### 1. Clone or Download the Project
Navigate to the project directory.

### 2. Set Up the Web Application
```bash
cd webapp
pip install flask
```

### 3. Set Up the Automation Framework
```bash
cd ../automation
pip install -r requirements.txt
```

## Running the Application

### Start the Flask Web Application
```bash
cd webapp
python app.py
```
The application will be available at `http://localhost:5000`

### Access the Application
- **Login Page**: http://localhost:5000
- **Forgot Password Page**: http://localhost:5000/forgot_password

### Valid Credentials
- Username: `admin`
- Password: `admin123`

## Executing Automation Tests

### Run All Tests
```bash
cd automation
pytest
```

### Run Specific Test Files
```bash
# Run login tests only
pytest tests/test_login.py

# Run forgot password tests only
pytest tests/test_forgot_password.py
```

### Run Tests with Verbose Output
```bash
pytest -v
```

### Generate HTML Test Report
```bash
pytest --html=report.html
```
The HTML report will be generated as `report.html` in the automation directory.

## Test Scenarios

### Login Tests
1. **Valid Login**: Successful login with correct credentials
2. **Invalid Username**: Error message for incorrect username
3. **Invalid Password**: Error message for incorrect password
4. **Empty Fields**: Validation for missing username/password

### Forgot Password Tests
1. **Valid Email**: Success message for valid email format
2. **Invalid Email**: Error message for invalid email format
3. **Empty Email**: Validation for missing email

## Enterprise QA Best Practices Followed

- **Page Object Model (POM)**: Separation of test logic from page-specific code
- **Data-Driven Testing**: Centralized test data management
- **Explicit Waits**: Robust synchronization with WebDriverWait
- **Comprehensive Logging**: Detailed execution logs for debugging
- **Exception Handling**: Proper error handling in test automation
- **Modular Architecture**: Reusable utilities and configurations
- **HTML Reporting**: Professional test execution reports
- **Cross-Browser Compatibility**: Easy configuration for different browsers
- **CI/CD Ready**: Framework designed for integration with CI/CD pipelines

## Additional Commands

### View Test Results in Browser
After generating the HTML report:
```bash
start report.html  # Windows
open report.html   # macOS
xdg-open report.html  # Linux
```

### Run Tests in Parallel (if pytest-xdist is installed)
```bash
pip install pytest-xdist
pytest -n 2  # Run tests in 2 parallel processes
```

## Troubleshooting

### Common Issues
1. **ChromeDriver Issues**: WebDriver Manager automatically handles driver downloads
2. **Port Conflicts**: Ensure port 5000 is available for the Flask app
3. **Import Errors**: Ensure all dependencies are installed from requirements.txt

### Logs
Check the console output for detailed logs during test execution.

## Contributing
This project follows HCLTech QA standards. For contributions:
1. Follow the existing code structure
2. Add appropriate logging
3. Include test cases for new features
4. Update documentation as needed

## License
This project is for educational and demonstration purposes.
