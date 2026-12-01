import allure
import pytest

from pages.base_page import assert_common
from pages.register_page import RegisterPage
from pages.login_page import LoginPage
from common.allure_utils import take_screenshot_allure
from common.env_utils import get_required_env

@allure.title("Scenario register 01 (TASK 1 — Register User): Register a new user")
def test_scenario_register_01(page, locator_data):
    """Register a new user."""
    locators = locator_data["locators"]
    register_page = RegisterPage(page, locators)
    login_page = LoginPage(page, locators)
    user_name = get_required_env("USER_NAME")
    email = get_required_env("EMAIL")
    password = get_required_env("PASSWORD")
    address = get_required_env("ADDRESS")
    
    try:
        # Register a new user and verify successful registration
        register_page.register(user_name, email, password, address)
        assert_common.verify_text_visible(page, "Account Created!")
        take_screenshot_allure(page)
        
        # Continue to the next page and verify the username is displayed
        register_page.continue_login()
        assert_common.verify_text_visible(page, user_name)
        take_screenshot_allure(page)
        
        # Logout the user after registration
        login_page.logout()
        
        # Delete the registered user account after the test
        login_page.login(email, password)
        register_page.delete_account()
        
    except Exception as e:
        pytest.fail(f"Test failed: {str(e)}")

@allure.title("Scenario register 02: Register a new user with email existing in the system")
def test_scenario_register_02(page, locator_data):
    """Register a new user with email existing in the system."""
    locators = locator_data["locators"]
    register_page = RegisterPage(page, locators)
    login_page = LoginPage(page, locators)
    user_name = get_required_env("USER_NAME")
    email = get_required_env("EMAIL")
    password = get_required_env("PASSWORD")
    address = get_required_env("ADDRESS")
    
    try:
        # Register a new user and verify successful registration
        register_page.register(user_name, email, password, address)
        assert_common.verify_text_visible(page, "Account Created!")
        take_screenshot_allure(page)
        
        # Continue to the next page and verify the username is displayed
        register_page.continue_login()
        assert_common.verify_text_visible(page, user_name)
        take_screenshot_allure(page)
        
        # Logout the user after registration
        login_page.logout()
        
        # Regiter with email existing in the system and verify the error message
        register_page.register_with_existing_mail(user_name, email)  
        assert_common.verify_text_visible(page, "Email Address already exist!")
        take_screenshot_allure(page)
        
        # Delete the registered user account after the test
        login_page.login(email, password)
        register_page.delete_account()
        
    except Exception as e:
        pytest.fail(f"Test failed: {str(e)}")