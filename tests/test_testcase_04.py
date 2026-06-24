import time

import pytest
from Pages.login_page import LoginPage
from Pages.cart_page import CartPage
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

def test_testcase_04(driver,username,password,expected):

    driver.get(BASE_URL)

    login_page = LoginPage(driver)
    login_page.login(username,password)

    time.sleep(3)
    cart_page = CartPage(driver)

    assert cart_page.is_cart_visible()

    print("Cart Icon Visible")
    print("TC04 Passed")