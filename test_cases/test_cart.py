import pytest

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.products_page import ProductsPage
from pages.cart_page import CartPage

pytestmark = pytest.mark.order(3)
@pytest.fixture
def cart_driver(logged_in_driver):

    products_page = ProductsPage(logged_in_driver)

    products_page.add_product_to_cart()
    products_page.open_cart()

    WebDriverWait(logged_in_driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "cart_item"))
    )

    return logged_in_driver


def test_view_cart(cart_driver):
    cart_page = CartPage(cart_driver)

    assert cart_page.get_cart_item_count() == 1


def test_cart_item_name(cart_driver):
    cart_page = CartPage(cart_driver)

    assert cart_page.get_item_name() == "Sauce Labs Backpack"


def test_cart_item_price(cart_driver):
    cart_page = CartPage(cart_driver)

    assert cart_page.get_item_price() == "$29.99"


def test_cart_item_quantity(cart_driver):
    cart_page = CartPage(cart_driver)

    assert cart_page.get_item_quantity() == "1"


def test_remove_product_from_cart(cart_driver):
    cart_page = CartPage(cart_driver)

    cart_page.remove_backpack()

    assert cart_page.get_cart_item_count() == 0
    assert cart_page.is_cart_badge_displayed() is False