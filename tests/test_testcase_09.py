import time

import pytest

from Pages.login_page import LoginPage
from Pages.inventory_page import InventoryPage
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


def test_testcase_09(driver, username, password, expected):
    driver.get(BASE_URL)
    login = LoginPage(driver)

    login.login(username, password)

    time.sleep(2)

    inventory = InventoryPage(driver)

    print("Selecting Low To High Sorting")

    inventory.select_sort_option("lohi")

    time.sleep(2)

    prices = inventory.get_product_prices()

    print("Displayed Prices :", prices)

    expected_prices = sorted(prices)

    assert prices == expected_prices

    print("Products Sorted Successfully")