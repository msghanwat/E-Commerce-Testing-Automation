import pytest

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

pytestmark = pytest.mark.order(4)

@pytest.fixture
def checkout_driver(logged_in_driver):

    products_page = ProductsPage(logged_in_driver)
    products_page.add_product_to_cart()
    products_page.open_cart()

    cart_page = CartPage(logged_in_driver)
    cart_page.wait_for_cart_page()

    WebDriverWait(logged_in_driver, 15).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "cart_item"))
    )

    cart_page.click_checkout()

    WebDriverWait(logged_in_driver, 10).until(
        EC.visibility_of_element_located((By.ID, "first-name"))
    )

    return logged_in_driver


def test_checkout_page(checkout_driver):
    checkout_page = CheckoutPage(checkout_driver)
    assert checkout_page.get_page_title() == "Checkout: Your Information"


def test_empty_first_name(checkout_driver):
    checkout_page = CheckoutPage(checkout_driver)
    checkout_page.enter_checkout_information("", "Ghanwat", "400001")
    checkout_page.click_continue()

    error = checkout_page.get_error_message()
    assert "First Name is required" in error


def test_empty_last_name(checkout_driver):
    checkout_page = CheckoutPage(checkout_driver)
    checkout_page.enter_checkout_information("Mitesh", "", "400001")
    checkout_page.click_continue()

    error = checkout_page.get_error_message()
    assert "Last Name is required" in error


def test_empty_postal_code(checkout_driver):
    checkout_page = CheckoutPage(checkout_driver)
    checkout_page.enter_checkout_information("Mitesh", "Ghanwat", "")
    checkout_page.click_continue()

    error = checkout_page.get_error_message()
    assert "Postal Code is required" in error


def test_successful_checkout(checkout_driver):
    checkout_page = CheckoutPage(checkout_driver)
    checkout_page.enter_checkout_information("Mitesh", "Ghanwat", "400001")
    checkout_page.click_continue()

    WebDriverWait(checkout_driver, 10).until(
        EC.visibility_of_element_located((By.ID, "finish"))
    )

    checkout_page.click_finish()

    confirmation = checkout_page.get_confirmation_message()
    assert confirmation == "Thank you for your order!"