import pytest

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
pytestmark = pytest.mark.order(1)

def test_valid_login(driver):
    login_page = LoginPage(driver)

    login_page.login("standard_user", "secret_sauce")

    title = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "title"))
    )

    assert title.text == "Products"


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("standard_user", "wrong_password", "Username and password do not match"),
        ("wrong_user", "secret_sauce", "Username and password do not match"),
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
        ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out")
    ],
    ids=[
        "Invalid_Password",
        "Invalid_Username",
        "Empty_Username",
        "Empty_Password",
        "Locked_User"
    ]
)
def test_invalid_login(driver, username, password, expected_error):
    login_page = LoginPage(driver)

    login_page.login(username, password)

    actual_error = login_page.get_error_message()

    assert expected_error in actual_error