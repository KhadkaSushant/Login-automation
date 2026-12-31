# Swag Labs Login Page Automation (Python + Selenium + Pytest)

This project implements a Page Object Model (POM) test automation framework for the **Swag Labs** (`https://www.saucedemo.com/`) login page using **Python**, **Selenium**, and **Pytest**.

## Project Structure

```text
login_automation/
├── .env.example          # Sample environment variables
├── .gitignore            # Git ignore rules
├── config.py             # Centralized configuration loader
├── pytest.ini            # Pytest configuration
├── requirements.txt      # Project dependencies
├── README.md             # Project documentation
├── pages/
│   ├── __init__.py
│   └── login_page.py     # Page Object for the Login page
└── tests/
    ├── __init__.py
    ├── conftest.py       # Pytest fixtures (WebDriver setup/teardown)
    ├── hooks.py          # Failure screenshot helper
    └── test_login.py     # Automated login test suite
```

## Locators Used

Based on the Swag Labs login DOM:
- **Username input:** `id="user-name"` (`data-test="username"`)
- **Password input:** `id="password"` (`data-test="password"`)
- **Login button:** `id="login-button"` (`data-test="login-button"`)
- **Error container:** `[data-test="error"]`

## Setup Instructions

1. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables (Optional):**
   Copy `.env.example` to `.env` and adjust browser, headless mode, or credentials if needed:
   ```bash
   cp .env.example .env
   ```

## Running Tests

Run the full test suite:
```bash
pytest
```

Run in headless mode:
```bash
HEADLESS=true pytest
```

If any test fails, a screenshot is automatically saved inside the `screenshots/` directory.
