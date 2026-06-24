import time

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium .webdriver.support import expected_conditions as EC
from Pages.login_page import LoginPage
from utilities.config import BASE_URL
from utilities.excel_reader import ExcelReader

login_data = ExcelReader.get_data(
    path="testdata/LoginData.xlsx",
    sheet="Login Details"
)

# Use only first row
login_data = [login_data[0]]

@pytest.mark.parametrize(
    "username,password,expected",
    login_data
)
def test_testcase_03(driver, username, password, expected):

    driver.get(BASE_URL)

    login_page = LoginPage(driver)

    try:
        login_page.close_password_popup()
    except:
        pass

    login_page.login(username, password)

    #open menu
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "react-burger-menu-btn"))
    ).click()


    #click logout
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
    ).click()

    print("Logout Clicked")

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    )

    current_url = driver.current_url

    print("Username:", username)
    print("Current URL:", current_url)

    assert current_url == BASE_URL

    print("Logout Validation Passed")
