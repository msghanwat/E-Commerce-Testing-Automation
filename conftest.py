
import pytest
import time
import re
import pytest_html
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



# 1. Common Browser Fixture

@pytest.fixture
def driver():

    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.get("https://www.saucedemo.com/")

    yield browser

    # Keep browser open for 5 seconds after test
    time.sleep(5)

    # Close browser
    browser.quit()


# 2. Login Fixture

@pytest.fixture
def logged_in_driver(driver):

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "title"))
    )

    return driver



# 3. Automatic Screenshot on Test Failure


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    # Process only actual test execution failures
    if report.when == "call":

        extra = getattr(report, "extras", [])

        if report.failed:

            driver = None

            # Find the Selenium browser instance
            for fixture_value in item.funcargs.values():
                if hasattr(fixture_value, "save_screenshot"):
                    driver = fixture_value
                    break

            if driver is not None:

                try:
                    screenshot_dir = Path(item.config.rootpath) / "screenshots"
                    screenshot_dir.mkdir(parents=True, exist_ok=True)

                    test_name = re.sub(
                        r"[^a-zA-Z0-9_-]",
                        "_",
                        item.name
                    )

                    screenshot_path = screenshot_dir / f"{test_name}.png"

                    success = driver.save_screenshot(str(screenshot_path))

                    if success:
                        print(f"\nScreenshot saved: {screenshot_path}")

                        # Attach screenshot to HTML report
                        extra.append(
                            pytest_html.extras.image(
                                str(screenshot_path),
                                name="Failure Screenshot"
                            )
                        )

                except Exception as error:
                    print(f"\nScreenshot error: {error}")

            else:
                print("\nBrowser driver not found.")

        report.extras = extra

