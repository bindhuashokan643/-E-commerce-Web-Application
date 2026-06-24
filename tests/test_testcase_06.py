import time

import pytest
from Pages.login_page import LoginPage
from Pages.inventory_page import InventoryPage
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


def test_testcase_06(driver, username, password, expected):
    driver.get(BASE_URL)
    login = LoginPage(driver)

    login.login(username, password)
    print("Login Successful")
    print(driver.current_url)
    time.sleep(2)

    inventory = InventoryPage(driver)
    print("Adding Product")
    inventory.add_random_products_to_cart(4)


    time.sleep(2)

    cart = CartPage(driver)
    print("Opening Cart")
    count = cart.get_cart_count()

    print(f"Cart Count : {count}")

    assert count == "4"

    cart.click_cart()

    title = cart.get_cart_title()

    print(f"Cart Page Title : {title}")

    assert title == "Your Cart"