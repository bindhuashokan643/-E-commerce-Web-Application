import time
import pytest
from Pages.login_page import LoginPage
from Pages.inventory_page import InventoryPage
from Pages.cart_page import CartPage
from Pages.menu_page import MenuPage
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


def test_testcase_10(driver, username, password, expected):
    driver.get(BASE_URL)
    print("Step 1 : Login")

    login = LoginPage(driver)
    login.login(username, password)


    time.sleep(2)

    print("Step 2 : Add Products")

    inventory = InventoryPage(driver)
    inventory.add_random_products_to_cart(4)

    time.sleep(2)

    cart = CartPage(driver)

    count_before = cart.get_cart_count()

    print("Cart Count Before Reset :", count_before)

    assert count_before == "4"

    time.sleep(2)

    print("Step 3 : Open Menu")

    menu = MenuPage(driver)
    menu.open_menu()

    time.sleep(2)

    print("Step 4 : Reset App State")

    menu.click_reset_app_state()

    time.sleep(2)

    count_after = cart.get_cart_count()

    print("Cart Count After Reset :", count_after)

    assert count_after == "0"

    print("TEST CASE 10 PASSED")