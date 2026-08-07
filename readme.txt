# OrangeHRM UI Automation Framework

## Overview
This project is a Selenium-based UI automation framework for the OrangeHRM demo application. It uses the Page Object Model (POM) design pattern and is built with Python, pytest, and pytest-html for reporting.

## Project Structure
```
OrangeHRM_Automation/
├── chromedriver.exe                # Chrome WebDriver executable
├── conftest.py                     # Pytest fixtures and setup
├── requirements.txt                # Python dependencies
├── pages/                          # Page Object Model classes
│   ├── add_employee_page.py
│   ├── dashboard_page.py
│   ├── employee_list_page.py
│   ├── login_page.py
│   └── pim_page.py
├── reports/                        # Test reports (HTML)
│   └── test-result.html
├── tests/                          # Test cases
│   └── test_orangehrm.py
└── ...
```

## Key Components
- **pages/**: Contains all page classes, each representing a page in the OrangeHRM app. Each class encapsulates element locators and actions for that page.
- **tests/**: Contains test scripts using the page objects.
- **conftest.py**: Sets up the Selenium WebDriver and provides fixtures for pytest.
- **reports/**: Stores generated HTML test reports.
- **requirements.txt**: Lists all required Python packages.

## Setup Instructions
1. **Clone the repository**
   ```
   git clone https://github.com/jasminepal/OrangeHRM-UIAutomation.git
   cd OrangeHRM-UIAutomation/OrangeHRM_Automation
   ```
2. **Create and activate a virtual environment (recommended)**
   ```
   python -m venv venv
   .\venv\Scripts\activate  --> For Windows. For MaC(source venv/bin/activate)
   ```
3. **Install dependencies**
   ```
   pip install -r requirements.txt
   pip install pytest-html
   ```
4. **Ensure `chromedriver.exe` is present in the project root and matches your Chrome version.**

## Running Tests
- To run all tests with detailed output and generate an HTML report:
  ```
  pytest -s -v --html=reports/test-result.html --self-contained-html
  ```
- The report will be available at `reports/test-result.html`.

## Notes
- The framework uses the Page Object Model for maintainability and scalability.
- Test data (employee names) can be modified in `tests/test_orangehrm.py`.
- The framework supports pagination handling and robust element waits.
- For best results, use the latest version of Chrome and the matching ChromeDriver.

## Troubleshooting
- If you see errors about missing modules, ensure your virtual environment is activated and dependencies are installed.
- If the HTML report is not generated, always use the `--self-contained-html` flag with pytest-html.
- For element not found errors, check that the OrangeHRM demo site is up and the locators are up to date.

## Author
- jasminepal

---
This README provides a quick start and reference for new users of the OrangeHRM UI Automation framework.
