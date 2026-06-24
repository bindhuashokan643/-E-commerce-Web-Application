import time
import pytest
from utilities.logger import get_logger
from Pages.login_page import LoginPage
from utilities.config import BASE_URL
from utilities.excel_reader import ExcelReader


login_data = ExcelReader.get_data(
    "testdata/LoginData.xlsx",
    "Login Details"
)


@pytest.mark.parametrize(
    "username,password,expected",
    login_data
)
def test_testcase_01(username, password, expected, driver):

    driver.get(BASE_URL)

    login_page = LoginPage(driver)
    login_page.close_password_popup()

    login_page.login(username, password)

    current_url = driver.current_url
    print("Current URL: ", current_url)

    logger=get_logger()
    if expected == "Pass":

        assert "inventory" in current_url or "inventory.html" in current_url

        logger.info(f"{username} Login Successful")

    else:

        assert "inventory" not in current_url

        logger.info(f"{username} Login Failed")

    if expected == "Pass":

        current_url = driver.current_url
        assert "inventory" in driver.current_url
    else:
        time.sleep(2)
        error_msg = login_page.get_error()
        print("Error msg: ", error_msg)
        if username == "locked_out_user":
            assert "locked out" in error_msg.lower()
            print("locked user validation passed")
        else:
            assert current_url == BASE_URL
            print(f"{username} validation passed")

    print("Username: ", username)
    print("Current URL: ", current_url)