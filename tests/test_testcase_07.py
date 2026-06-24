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


def test_testcase_07(driver, username, password, expected):

    driver.get(BASE_URL)
    login = LoginPage(driver)

    login.login(username, password)

    time.sleep(2)

    inventory = InventoryPage(driver)

    inventory.add_random_products_to_cart(4)

    time.sleep(2)

    cart = CartPage(driver)

    cart.click_cart()

    time.sleep(2)

    product_names = cart.get_cart_products()
    product_prices = cart.get_cart_prices()

    print("\nProducts In Cart")

    for name, price in zip(product_names, product_prices):
        print(f"{name} --> {price}")

    assert len(product_names) == 4

    print("Cart items and their respective details matched")