from pages.products_page import ProductsPage
import pytest

pytestmark = pytest.mark.order(2)

def test_product_listing(logged_in_driver):
    products_page = ProductsPage(logged_in_driver)
    assert products_page.get_product_count() == 6


def test_product_name(logged_in_driver):
    products_page = ProductsPage(logged_in_driver)
    assert products_page.get_first_product_name() == "Sauce Labs Backpack"


def test_product_price(logged_in_driver):
    products_page = ProductsPage(logged_in_driver)
    assert products_page.get_first_product_price() == "$29.99"


def test_sort_products_by_price(logged_in_driver):
    products_page = ProductsPage(logged_in_driver)
    products_page.sort_products_low_to_high()

    prices = products_page.get_all_product_prices()
    assert prices == sorted(prices)


def test_add_product_to_cart(logged_in_driver):
    products_page = ProductsPage(logged_in_driver)
    products_page.add_product_to_cart()

    assert products_page.get_cart_badge_count() == "1"