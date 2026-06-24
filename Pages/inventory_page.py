import time
from selenium.webdriver.common.by import By
import random
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from Pages.base_page import BasePage


class InventoryPage(BasePage):
    # Locators
    product_names = (By.CLASS_NAME, "inventory_item_name")
    product_prices = (By.CLASS_NAME, "inventory_item_price")
    add_buttons = (By.XPATH, "//button[contains(text(),'Add to cart')]")
    sort_dropdown =(By.CLASS_NAME, "product_sort_container")



    # Get all products
    def get_all_products(self):

        names = self.driver.find_elements(*self.product_names)
        prices = self.driver.find_elements(*self.product_prices)

        product_list = []

        for i in range(len(names)):

            name = names[i].text
            price = prices[i].text

            product_list.append(
                {
                    "name": name,
                    "price": price
                }
            )

        return product_list

    # Select random 4 products
    def get_random_four_products(self):

        all_products = self.get_all_products()

        random_products = random.sample(all_products, 4)

        return random_products

    def add_random_products_to_cart(self, count=4):
        wait = WebDriverWait(self.driver, 10)
        buttons = self.driver.find_elements(*self.add_buttons)
        print("Products Loaded")
        time.sleep(2)

        selected_indexes = random.sample(range(len(buttons)), count)
        for index in selected_indexes:
            buttons[index].click()
            print(f"Product {index+1}Added")
            time.sleep(2)

        return selected_indexes

    def select_sort_option(self, value):

        dropdown = Select( self.driver.find_element(*self.sort_dropdown))


        dropdown.select_by_value(value)

    def get_product_prices(self):

        prices = self.driver.find_elements(

            *self.product_prices

        )

        return [

            float(price.text.replace("$", ""))

            for price in prices

        ]