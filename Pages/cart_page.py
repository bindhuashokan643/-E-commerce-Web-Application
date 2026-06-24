from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from Pages.base_page import BasePage


class CartPage(BasePage):

    # Locators
    cart_icon = (By.CLASS_NAME, "shopping_cart_link")
    cart_badge = (By.CLASS_NAME, "shopping_cart_badge")
    cart_title = (By.CLASS_NAME, "title")
    cart_items = (By.CLASS_NAME, "inventory_item_name")
    cart_prices = (By.CLASS_NAME, "inventory_item_price")

    def __init__(self,driver):
        super().__init__(driver)


    def click_cart(self):
        self.driver.find_element(*self.cart_icon).click()

    def is_cart_visible(self):
        return self.driver.find_element(*self.cart_icon).is_displayed()

    def get_cart_title(self):
        return self.driver.find_element(*self.cart_title).text

    def get_cart_count(self):
        try:
            return self.driver.find_element(*self.cart_badge).text
        except:
            return "0"

    def get_cart_products(self):

        products = self.driver.find_elements(*self.cart_items)

        return [product.text for product in products]

    def get_cart_prices(self):

        prices = self.driver.find_elements(*self.cart_prices)

        return [price.text for price in prices]

    def is_cart_empty(self):

        try:

            badge = self.driver.find_element(*self.cart_badge)

            return badge.text == "0"

        except NoSuchElementException:

            return True