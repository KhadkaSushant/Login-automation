from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import Config


class LoginPage:
    # Locators based on the Swag Labs DOM
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    LOGIN_LOGO = (By.CLASS_NAME, "login_logo")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)

    def open(self):
        """Navigate to the Swag Labs login page."""
        self.driver.get(Config.BASE_URL)
        self.wait.until(EC.visibility_of_element_located(self.LOGIN_LOGO))
        return self

    def enter_username(self, username: str):
        """Clear and enter the username."""
        element = self.wait.until(EC.visibility_of_element_located(self.USERNAME_INPUT))
        element.clear()
        element.send_keys(username)
        return self

    def enter_password(self, password: str):
        """Clear and enter the password."""
        element = self.wait.until(EC.visibility_of_element_located(self.PASSWORD_INPUT))
        element.clear()
        element.send_keys(password)
        return self

    def click_login(self):
        """Click the login submit button."""
        element = self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON))
        element.click()
        return self

    def login(self, username: str, password: str):
        """Perform the full login action."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        return self

    def get_error_message(self) -> str:
        """Retrieve the text of the error message container."""
        element = self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE))
        return element.text

    def is_error_displayed(self) -> bool:
        """Check if an error message is visible."""
        try:
            self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE))
            return True
        except Exception:
            return False

    def is_login_button_visible(self) -> bool:
        """Check if the login button is visible on the page."""
        try:
            self.wait.until(EC.visibility_of_element_located(self.LOGIN_BUTTON))
            return True
        except Exception:
            return False
