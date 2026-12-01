import allure
import pytest

from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.base_page import assert_common, step_common
from common.env_utils import get_required_env
from common.allure_utils import take_screenshot_allure

@allure.title("Scenario login 01 (TASK 2 — Login User): Login with the registered user credentials")
def test_scenario_login_01(page, locator_data):
    """Login with the registered user credentials"""
    locators = locator_data["locators"]
    login_page = LoginPage(page, locators)
    register_page = RegisterPage(page, locators)
    user_name = get_required_env("USER_NAME")
    email = get_required_env("EMAIL")
    password = get_required_env("PASSWORD")
    address = get_required_env("ADDRESS")
    
    try:
        # Register a new user
        register_page.register(user_name, email, password, address)
        register_page.continue_login()
        login_page.logout()
        
        # Login with the registered user credentials and verify successful login
        login_page.login(email, password)
        assert_common.verify_text_visible(page, user_name)
        take_screenshot_allure(page)
        login_page.logout()
        
        # Delete the registered user account after the test
        login_page.login(email, password)
        register_page.delete_account()
        
    except Exception as e:
        pytest.fail(f"Test failed: {str(e)}")
        
@allure.title("Scenario login 02: Login with the email empty")
def test_scenario_login_02(page, locator_data):
    """Submit the login form with an empty email and verify native validation."""
    locators = locator_data["locators"]
    login_page = LoginPage(page, locators)
    
    try:
        # Open the home page and navigate to the login page
        login_page.open_home_page()
        step_common.click_element_by_xpath(page, locators["function_common"]["xpath_login_link"])
        
        # Submit the login form with an empty email and verify native validation
        assert_common.verify_required_field_validation(page, locators["function_login"]["input_login_email"])
        take_screenshot_allure(page)
        
    except Exception as e:
        pytest.fail(f"Test failed: {str(e)}")


@allure.title("Scenario login 03: Login with the password empty")
def test_scenario_login_03(page, locator_data):
    """Submit the login form with an empty password and verify native validation."""
    locators = locator_data["locators"]
    login_page = LoginPage(page, locators)
    
    try:
        # Open the home page and navigate to the login page
        login_page.open_home_page()
        step_common.click_element_by_xpath(page, locators["function_common"]["xpath_login_link"])
        
        # Submit the login form with an empty password and verify native validation
        assert_common.verify_required_field_validation(page, locators["function_login"]["input_login_password"])
        take_screenshot_allure(page)
        
    except Exception as e:
        pytest.fail(f"Test failed: {str(e)}")

@allure.title("Scenario login 04: Login with an invalid email and verify the error message")
def test_scenario_login_04(page, locator_data):
    """Login with an invalid email and verify the error message."""
    locators = locator_data["locators"]
    login_page = LoginPage(page, locators)
    register_page = RegisterPage(page, locators)
    user_name = get_required_env("USER_NAME")
    email = get_required_env("EMAIL")
    password = get_required_env("PASSWORD")
    address = get_required_env("ADDRESS")
    
    try:
        # Register a new user without deleting the account after registration
        register_page.register(user_name, email, password, address)
        register_page.continue_login()
        login_page.logout()
        
        # Login with an invalid email and verify the error message
        login_page.login("invalid@gmail.com", password)
        assert_common.verify_text_visible(page, "Your email or password is incorrect!")
        take_screenshot_allure(page)
        
        # Delete the registered user account after the test
        login_page.fill_form_and_login(email, password)
        register_page.delete_account()
        
    except Exception as e:
        pytest.fail(f"Test failed: {str(e)}")    

@allure.title("Scenario login 05 (TASK 5 — Negative Test Case): Login with an invalid password and verify the error message")
def test_scenario_login_05(page, locator_data):
    """Login with an invalid password and verify the error message."""
    locators = locator_data["locators"]
    login_page = LoginPage(page, locators)
    register_page = RegisterPage(page, locators)
    user_name = get_required_env("USER_NAME")
    email = get_required_env("EMAIL")
    password = get_required_env("PASSWORD")
    address = get_required_env("ADDRESS")
    
    try:
        # Register a new user without deleting the account after registration
        register_page.register(user_name, email, password, address)
        register_page.continue_login()
        login_page.logout()
        
        # Login with an invalid password and verify the error message
        login_page.login(email, "invalidpassword")
        assert_common.verify_text_visible(page, "Your email or password is incorrect!")
        take_screenshot_allure(page)
        
        # Delete the registered user account after the test
        login_page.fill_form_and_login(email, password)
        register_page.delete_account()
        
    except Exception as e:
        pytest.fail(f"Test failed: {str(e)}")    