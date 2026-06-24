import pytest
from Pages.login_page import LoginPage
from utilities.config import BASE_URL
from utilities.excel_reader import ExcelReader

Login_data = ExcelReader.get_data(
    "testdata/LoginData.xlsx",
    "Invalid Login")


@pytest.mark.parametrize(
    "username,password,expected",
    Login_data)



def test_testcase_02(driver, username, password, expected):

    driver.get(BASE_URL)

    login_page = LoginPage(driver)

    try:
        login_page.close_password_popup()
    except:
        pass

    login_page.login(username, password)

    error_msg = login_page.get_error()

    print("Error Message:", error_msg)

    assert "Epic sadface" in error_msg

    print("Invalid Login Validation Passed")