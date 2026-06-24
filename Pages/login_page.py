from selenium.webdriver.common.by import By
from Pages.base_page import BasePage


class LoginPage(BasePage):

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")
    ERROR_MSG = (By.XPATH, "//h3[@data-test='error']")

    menu_btn = (By.ID, "react-bueger-menu-btn")
    logout_btn = (By.ID, "logout_sidebar_link")

    def __init__(self, driver):
        super().__init__(driver)

    def login(self, username, password):
        self.enter_text(self.USERNAME, username)
        self.enter_text(self.PASSWORD, password)
        self.click_element(self.LOGIN_BTN)

    def get_error(self):
        return self.get_text(self.ERROR_MSG)

    def logout(self):
        self.driver.find_element(*self.menu_btn).click()
        self.driver.implicitly_wait(10)
        self.driver.find_element(*self.logout_btn).click()