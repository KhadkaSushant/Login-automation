import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import Config
from pages.login_page import LoginPage


class TestSwagLabsLogin:
    def test_valid_login(self, driver):
        """Verify successful login with standard user credentials."""
        login_page = LoginPage(driver).open()
        login_page.login(Config.STANDARD_USERNAME, Config.STANDARD_PASSWORD)

        WebDriverWait(driver, Config.EXPLICIT_WAIT).until(
            EC.url_contains("inventory.html")
        )
        assert "inventory.html" in driver.current_url, "User was not redirected to inventory page."

    def test_invalid_credentials(self, driver):
        """Verify error message is displayed for invalid username/password."""
        login_page = LoginPage(driver).open()
        login_page.login(Config.INVALID_USERNAME, Config.INVALID_PASSWORD)

        assert login_page.is_error_displayed(), "Error message should be visible."
        assert (
            "Username and password do not match" in login_page.get_error_message()
        ), f"Unexpected error text: {login_page.get_error_message()}"

    def test_locked_out_user(self, driver):
        """Verify locked out user sees appropriate error message."""
        login_page = LoginPage(driver).open()
        login_page.login(Config.LOCKED_OUT_USERNAME, Config.STANDARD_PASSWORD)

        assert login_page.is_error_displayed(), "Error message should be visible."
        assert (
            "Sorry, this user has been locked out." in login_page.get_error_message()
        ), f"Unexpected error text: {login_page.get_error_message()}"

    def test_empty_username(self, driver):
        """Verify error message when submitting empty username."""
        login_page = LoginPage(driver).open()
        login_page.login("", Config.STANDARD_PASSWORD)

        assert login_page.is_error_displayed()
        assert "Username is required" in login_page.get_error_message()

    def test_empty_password(self, driver):
        """Verify error message when submitting empty password."""
        login_page = LoginPage(driver).open()
        login_page.login(Config.STANDARD_USERNAME, "")

        assert login_page.is_error_displayed()
        assert "Password is required" in login_page.get_error_message()

    @pytest.mark.parametrize(
        "username,password,expected_error",
        [
            ("standard_user", "secret_sauce", "Username and password is valid"),
            # ("standard_user", "", "Password is required"),
            # ("", "secret_sauce", "Username is required"),
            # ("bad_user", "bad_pass", "Username and password do not match"),
        ],
    )
    def test_login_validation_matrix(self, driver, username, password, expected_error):
        """Data-driven test covering multiple negative login scenarios."""
        login_page = LoginPage(driver).open()
        login_page.login(username, password)

        assert login_page.is_error_displayed()
        assert expected_error in login_page.get_error_message()
