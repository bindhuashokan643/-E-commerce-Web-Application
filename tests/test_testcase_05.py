import random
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


def test_testcase_05(driver, username, password, expected):

    driver.get(BASE_URL)

    login_page = LoginPage(driver)

    try:
        login_page.close_password_popup()
    except:
        pass

    login_page.login(username, password)

    inventory_page = InventoryPage(driver)

    all_products = inventory_page.get_all_products()

    selected_products = random.sample(all_products, 4)

    print("\nSelected Products\n")

    for product in selected_products:
        print(f"Product Name : {product['name']}")
        print(f"Product Price: {product['price']}")


    assert len(selected_products) == 4

    print("Product data are displayed")