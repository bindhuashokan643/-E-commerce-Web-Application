from selenium.webdriver.common.by import By
from Pages.base_page import BasePage


class CheckoutPage(BasePage):

    checkout_btn = (By.ID, "checkout")
    first_name = (By.ID, "first-name")
    last_name = (By.ID, "last-name")
    postal_code = (By.ID, "postal-code")
    continue_btn = (By.ID, "continue")
    finish_btn = (By.ID, "finish")

    complete_header = (By.CLASS_NAME, "complete-header")

    def click_checkout(self):
        self.driver.find_element(*self.checkout_btn).click()

    def enter_checkout_details(self, fname, lname, zip_code):
        self.driver.find_element(*self.first_name).send_keys(fname)
        self.driver.find_element(*self.last_name).send_keys(lname)
        self.driver.find_element(*self.postal_code).send_keys(zip_code)

    def click_continue(self):
        self.driver.find_element(*self.continue_btn).click()

    def click_finish(self):
        self.driver.find_element(*self.finish_btn).click()

    def get_confirmation_message(self):
        return self.driver.find_element(*self.complete_header).text