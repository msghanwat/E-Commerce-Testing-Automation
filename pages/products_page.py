
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class ProductsPage:

    def __init__(self, driver):
        self.driver = driver

        # Locators
        self.page_title = (By.CLASS_NAME, "title")
        self.product_items = (By.CLASS_NAME, "inventory_item")
        self.product_names = (By.CLASS_NAME, "inventory_item_name")
        self.product_prices = (By.CLASS_NAME, "inventory_item_price")
        self.sort_dropdown = (By.CLASS_NAME, "product_sort_container")
        self.cart_badge = (By.CLASS_NAME, "shopping_cart_badge")
        self.cart_icon = (By.CLASS_NAME, "shopping_cart_link")
        self.add_backpack_button = (
            By.ID, "add-to-cart-sauce-labs-backpack"
        )

    def get_page_title(self):
        title = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.page_title)
        )
        return title.text

    def get_product_count(self):
        return len(self.driver.find_elements(*self.product_items))

    def get_first_product_name(self):
        return self.driver.find_elements(*self.product_names)[0].text

    def get_first_product_price(self):
        return self.driver.find_elements(*self.product_prices)[0].text

    def sort_products_low_to_high(self):
        dropdown = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.sort_dropdown)
        )
        Select(dropdown).select_by_value("lohi")

    def get_all_product_prices(self):
        prices = self.driver.find_elements(*self.product_prices)
        return [
            float(price.text.replace("$", ""))
            for price in prices
        ]

    def add_product_to_cart(self):
        button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.add_backpack_button)
        )
        button.click()

    def get_cart_badge_count(self):
        return self.driver.find_element(*self.cart_badge).text

    def open_cart(self):
        self.driver.find_element(*self.cart_icon).click()
