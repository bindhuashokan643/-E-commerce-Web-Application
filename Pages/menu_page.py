from selenium.webdriver.common.by import By
from Pages.base_page import BasePage


class MenuPage(BasePage):

    menu_btn = (By.ID, "react-burger-menu-btn")
    reset_app_state = (By.ID, "reset_sidebar_link")

    def open_menu(self):
        self.driver.find_element(*self.menu_btn).click()

    def click_reset_app_state(self):
        self.driver.find_element(*self.reset_app_state).click()