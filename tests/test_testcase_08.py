import time
import pytest
from Pages.login_page import LoginPage
from Pages.inventory_page import InventoryPage
from Pages.cart_page import CartPage
from utilities.config import BASE_URL
from utilities.excel_reader import ExcelReader
from Pages.checkout_page import CheckoutPage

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

def test_testcase_08(driver, username, password, expected):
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

    checkout = CheckoutPage(driver)

    print("Proceeding To Checkout")

    checkout.click_checkout()

    time.sleep(2)

    checkout.enter_checkout_details(
        "Pooj",
        "Shaj",
        "600001"
    )

    time.sleep(2)

    checkout.click_continue()

    time.sleep(2)

    driver.save_screenshot("screenshots/order_summary.png")

    print("Screenshot Captured")

    checkout.click_finish()

    time.sleep(2)

    message = checkout.get_confirmation_message()

    print("Confirmation Message :", message)

    assert message == "Thank you for your order!"