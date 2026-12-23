
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:

    def __init__(self, driver):
        self.driver = driver

        # Locators
        self.first_name_input = (By.ID, "first-name")
        self.last_name_input = (By.ID, "last-name")
        self.postal_code_input = (By.ID, "postal-code")
        self.continue_button = (By.ID, "continue")
        self.finish_button = (By.ID, "finish")
        self.error_message = (By.CSS_SELECTOR, '[data-test="error"]')
        self.confirmation_message = (By.CLASS_NAME, "complete-header")
        self.page_title = (By.CLASS_NAME, "title")

    # Enter first name
    def enter_first_name(self, first_name):
        self.driver.find_element(*self.first_name_input).send_keys(first_name)

    # Enter last name
    def enter_last_name(self, last_name):
        self.driver.find_element(*self.last_name_input).send_keys(last_name)

    # Enter postal code
    def enter_postal_code(self, postal_code):
        self.driver.find_element(*self.postal_code_input).send_keys(postal_code)

    # Fill checkout information
    def enter_checkout_information(self, first_name, last_name, postal_code):
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_postal_code(postal_code)

    # Click Continue
    def click_continue(self):
        self.driver.find_element(*self.continue_button).click()

    # Click Finish
    def click_finish(self):
        button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.finish_button)
        )
        button.click()

    # Get validation error
    def get_error_message(self):
        error = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.error_message)
        )
        return error.text

    # Get confirmation message
    def get_confirmation_message(self):
        confirmation = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.confirmation_message)
        )
        return confirmation.text

    # Get page title
    def get_page_title(self):
        return self.driver.find_element(*self.page_title).text
