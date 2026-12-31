import os
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def take_failure_screenshot(driver, test_name: str):
    """Capture and save a screenshot when a test fails."""
    screenshots_dir = os.path.join(os.getcwd(), "screenshots")
    os.makedirs(screenshots_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = test_name.replace("/", "_").replace("::", "_")
    file_path = os.path.join(screenshots_dir, f"{safe_name}_{timestamp}.png")

    driver.save_screenshot(file_path)
    print(f"Screenshot saved to: {file_path}")
    return file_path


# Initialize the browser
driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")
driver.maximize_window()

try:
    wait = WebDriverWait(driver, 10)

    # Locate and fill Username
    username_field = wait.until(EC.visibility_of_element_located((By.ID, "user-name")))
    username_field.send_keys("standard_user")

    # Locate and fill Password
    password_field = driver.find_element(By.ID, "password")
    password_field.send_keys("secret_sauce")

    # Click Login button
    login_button = driver.find_element(By.ID, "login-button")
    login_button.click()

    # Optional: Verify successful login by checking the URL
    wait.until(EC.url_contains("inventory.html"))
    print("Login successful!")

    # Uncomment the line below if you also want a screenshot when login passes:
    # take_failure_screenshot(driver, "login_success")

except Exception as e:
    # Capture screenshot if anything fails
    take_failure_screenshot(driver, "login_failure")
    print(f"Test failed: {e}")
    raise

finally:
    # Close the browser
    driver.quit()