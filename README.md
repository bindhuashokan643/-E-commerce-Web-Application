Automated Testing of E-Commerce Web Application

Project Title

Automated Testing of SauceDemo E-Commerce Web Application using Selenium Python

⸻

Project Objective

The objective of this project is to automate the testing of the SauceDemo E-Commerce application using Selenium WebDriver with Python. The framework validates critical functionalities such as login, logout, cart operations, product selection, checkout process, sorting functionality, and reset application state.

The framework is designed using the Page Object Model (POM) design pattern and follows Data Driven Testing Framework (DDTF) principles by reading test data from Excel files.

⸻

Application Under Test

URL:
https://www.saucedemo.com/

⸻

Technologies Used

* Python
* Selenium WebDriver
* PyTest
* OpenPyXL
* Allure Reports
* PyTest HTML Reports
* Jenkins
* Logging Module
* Page Object Model (POM)

⸻

Framework Features

* Page Object Model (POM)
* Data Driven Testing Framework (DDTF)
* Excel Data Handling using OpenPyXL
* PyTest Markers
* PyTest Parametrization
* Logging Implementation
* Screenshot Capture on Failure
* Allure Reporting
* Jenkins Integration
* Exception Handling
* Browser Auto Close after Execution

⸻

Project Structure

E-commerce Web Application

├── Pages

│   ├── base_page.py

│   ├── login_page.py

│   ├── inventory_page.py

│   ├── cart_page.py

│   ├── checkout_page.py

│   └── menu_page.py

├── tests

│   ├── test_testcase_01.py

│   ├── test_testcase_02.py

│   ├── test_testcase_03.py

│   ├── test_testcase_04.py

│   ├── test_testcase_05.py

│   ├── test_testcase_06.py

│   ├── test_testcase_07.py

│   ├── test_testcase_08.py

│   ├── test_testcase_09.py

│   └── test_testcase_10.py

├── utilities

│   ├── config.py

│   ├── excel_reader.py

│   ├── logger.py

│   └── screenshots.py

├── testdata

│   └── LoginData.xlsx

├── screenshots

├── reports

├── allure-results

├── conftest.py

├── pytest.ini

├── requirements.txt

└── README.md

⸻

Test Cases Covered

Test Case 01

Login with predefined users and validate login behavior.

Test Case 02

Login using invalid credentials and validate error handling.

Test Case 03

Validate logout functionality.

Test Case 04

Validate cart icon visibility after login.

Test Case 05

Randomly select four products and capture product details.

Test Case 06

Add selected products to cart and validate cart count.

Test Case 07

Validate product details displayed inside cart.

Test Case 08

Complete checkout process and validate order confirmation.

Test Case 09

Validate product sorting functionality.

Test Case 10

Validate Reset App State functionality.

⸻

Data Driven Testing

Excel file location:

testdata/LoginData.xlsx




⸻

Screenshots

Screenshots are automatically captured whenever a test fails.

Screenshot Location:

screenshots/

⸻

PyTest Markers

Available markers:

* smoke
* regression
* login
* cart
* checkout

Run smoke tests:

pytest -m smoke

Run regression tests:

pytest -m regression

⸻

Generate HTML Report

pytest –html=reports/report.html

⸻



Generate Allure Report

pytest –alluredir=allure-results

allure serve allure-results

⸻

Jenkins Integration

The project supports Jenkins Continuous Integration.

Pipeline Stages:

1. Checkout Source Code
2. Install Dependencies
3. Execute PyTest Suite
4. Generate Allure Report
5. Publish Results



⸻

Browser Management

PyTest Fixtures are used for browser initialization and cleanup.

The browser automatically closes after all test cases have been executed.



⸻

Installation

Install dependencies:

pip install -r requirements.txt

⸻



Execute Tests

Run all tests:

pytest -v

Run specific test:

pytest tests/test_testcase_01.py

Run smoke suite:

pytest -m smoke

Run regression suite:

pytest -m regression

⸻

Expected Results

* Successful execution of all 10 test cases.
* Detailed logs generated.
* Screenshots captured for failures.
* HTML and Allure reports generated.
* Browser closed automatically after execution.

