import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from config import Config
from tests.hooks import take_failure_screenshot


@pytest.fixture(scope="function")
def driver(request):
    """Initialize and yield the WebDriver instance, then quit after test."""
    if Config.BROWSER == "firefox":
        options = FirefoxOptions()
        if Config.HEADLESS:
            options.add_argument("--headless")
        web_driver = webdriver.Firefox(options=options)
    else:
        options = ChromeOptions()
        if Config.HEADLESS:
            options.add_argument("--headless=new")
        options.add_argument("--start-maximized")
        options.add_argument("--disable-gpu")
        web_driver = webdriver.Chrome(options=options)

    yield web_driver

    # Capture screenshot on test failure
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        take_failure_screenshot(web_driver, request.node.name)

    web_driver.quit()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    """Store test execution status on the test node for fixture teardown."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
