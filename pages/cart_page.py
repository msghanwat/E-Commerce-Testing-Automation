
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    def __init__(self, driver):
        self.driver = driver

        # Locators
        self.cart_items = (By.CLASS_NAME, "cart_item")
        self.item_names = (By.CLASS_NAME, "inventory_item_name")
        self.item_prices = (By.CLASS_NAME, "inventory_item_price")
        self.item_quantities = (By.CLASS_NAME, "cart_quantity")
        self.remove_backpack_button = (
            By.ID, "remove-sauce-labs-backpack"
        )
        self.cart_badge = (By.CLASS_NAME, "shopping_cart_badge")
        self.checkout_button = (By.ID, "checkout")
        self.cart_title = (By.CLASS_NAME, "title")

    # Wait until cart page is visible
    def wait_for_cart_page(self):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.cart_title)
        )

    # Get number of items in cart
    def get_cart_item_count(self):
        return len(self.driver.find_elements(*self.cart_items))

    # Get product name
    def get_item_name(self):
        return self.driver.find_element(*self.item_names).text

    # Get product price
    def get_item_price(self):
        return self.driver.find_element(*self.item_prices).text

    # Get product quantity
    def get_item_quantity(self):
        return self.driver.find_element(*self.item_quantities).text

    # Remove backpack from cart
    def remove_backpack(self):
        self.driver.find_element(*self.remove_backpack_button).click()

    # Check whether cart badge exists
    def is_cart_badge_displayed(self):
        return len(self.driver.find_elements(*self.cart_badge)) > 0

    # Click checkout
    def click_checkout(self):
        button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.checkout_button)
        )
        button.click()
