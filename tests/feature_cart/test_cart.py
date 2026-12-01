import allure
import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.base_page import assert_common
from common.allure_utils import take_screenshot_allure
from common.env_utils import get_required_env

@allure.title("Scenario cart 01 (TASK 3 — Add Product To Cart): Add a selected product and verify cart details")
def test_scenario_cart_01(page, locator_data):
    """Add a product with a selected quantity and verify its cart details."""
    locators = locator_data["locators"]
    cart_page = CartPage(page, locators)
    login_page = LoginPage(page, locators)

    try:
        # Add product 2 with quantity 3 to the cart and verify its details
        login_page.open_home_page()
        expected_product = cart_page.add_product_to_cart(product_id=2, quantity=3)
        cart_page.verify_product_in_cart(expected_product)
        take_screenshot_allure(page)
        
        # Add product 4 with quantity 5 to the cart and verify its details
        login_page.open_home_page()
        expected_product = cart_page.add_product_to_cart(product_id=4, quantity=5)
        cart_page.verify_product_in_cart(expected_product)
        take_screenshot_allure(page)
        
    except Exception as e:
            pytest.fail(f"Test failed: {str(e)}")

@allure.title("Scenario cart 02: Delete a product from the cart and verify the remaining products")
def test_scenario_cart_02(page, locator_data):
    """Delete a product from the cart and verify that the remaining products are still present."""
    locators = locator_data["locators"]
    cart_page = CartPage(page, locators)
    login_page = LoginPage(page, locators)

    try: 
        # Add products to the cart
        login_page.open_home_page()
        product_1 = cart_page.add_product_to_cart(product_id=1, quantity=3)
        cart_page.verify_product_in_cart(product_1)
        take_screenshot_allure(page)
        
        # Add product 4 with quantity 5 to the cart and verify its details
        login_page.open_home_page()
        product_4 = cart_page.add_product_to_cart(product_id=4, quantity=5)
        cart_page.verify_product_in_cart(product_4)
        take_screenshot_allure(page)

        # Add product 6 with quantity 2 to the cart and verify its details
        login_page.open_home_page()
        product_6 = cart_page.add_product_to_cart(product_id=6, quantity=2)
        cart_page.verify_product_in_cart(product_6)
        take_screenshot_allure(page)

        # Delete product 6 from the cart and verify that product 1 and product 4 are still present
        cart_page.delete_product_from_cart(product_id=6)
        
        # Verify that product 1 and product 4 are still present in the cart
        cart_page.verify_product_in_cart(product_1)
        cart_page.verify_product_in_cart(product_4)
        take_screenshot_allure(page)
        
    except Exception as e:
            pytest.fail(f"Test failed: {str(e)}")
    
@allure.title("Scenario cart 03: Verify cart contents persist after logout and login")
def test_scenario_cart_03(page, locator_data):
    """Verify that the cart contents persist after logging out and logging back in."""
    locators = locator_data["locators"]
    cart_page = CartPage(page, locators)
    login_page = LoginPage(page, locators)
    register_page = RegisterPage(page, locators)
    user_name = get_required_env("USER_NAME")
    email = get_required_env("EMAIL")
    password = get_required_env("PASSWORD")
    address = get_required_env("ADDRESS")

    try:
        # Register a new user 
        register_page.register(user_name, email, password, address)
        
        # Continue to the next page
        register_page.continue_login()
                
        # Add product 4 with quantity 1 to the cart and verify its details
        expected_product = cart_page.add_product_to_cart(product_id=4, quantity=1)
        cart_page.verify_product_in_cart(expected_product)
        take_screenshot_allure(page)
        
        # Add product 2 with quantity 2 to the cart and verify its details
        login_page.open_home_page()
        expected_product = cart_page.add_product_to_cart(product_id=2, quantity=2)
        cart_page.verify_product_in_cart(expected_product)
        take_screenshot_allure(page)
        
        # Logout the user and log back in to verify that the cart contents persist
        login_page.logout()
        login_page.login(email, password)
        cart_page.verify_product_in_cart(expected_product)
        take_screenshot_allure(page)
        
        # Delete the registered user account after the test
        register_page.delete_account()

    except Exception as e:
            pytest.fail(f"Test failed: {str(e)}")
            
@allure.title("Scenario cart 04: Verify cart contents are empty after logout and login")
def test_scenario_cart_04(page, locator_data):
    """Verify that the cart contents are empty after logging out and logging back in."""
    locators = locator_data["locators"]
    cart_page = CartPage(page, locators)
    login_page = LoginPage(page, locators)
    register_page = RegisterPage(page, locators)
    user_name = get_required_env("USER_NAME")
    email = get_required_env("EMAIL")
    password = get_required_env("PASSWORD")
    address = get_required_env("ADDRESS")

    try:
        # Register a new user 
        register_page.register(user_name, email, password, address)
        
        # Continue to the next page
        register_page.continue_login()
                
        # Add product 4 with quantity 1 to the cart and verify its details
        expected_product = cart_page.add_product_to_cart(product_id=4, quantity=1)
        cart_page.verify_product_in_cart(expected_product)
        take_screenshot_allure(page)
        
        # Delete product 4 from the cart and verify cart empty state
        cart_page.delete_product_from_cart(product_id=4)
        assert_common.verify_text_visible(page, "Cart is empty!")
        take_screenshot_allure(page)
        
        # Logout the user and log back in to verify that the cart contents persist
        login_page.logout()
        login_page.login(email, password)
        cart_page.open_cart_page()
        assert_common.verify_text_visible(page, "Cart is empty!")
        take_screenshot_allure(page)
        
        # Delete the registered user account after the test
        register_page.delete_account()

    except Exception as e:
            pytest.fail(f"Test failed: {str(e)}")
            
@allure.title("Scenario cart 05: Add a product by clicking Add to cart repeatedly")
def test_scenario_cart_05(page, locator_data):
    """Verify repeated Add to cart clicks add the expected quantity."""
    locators = locator_data["locators"]
    cart_page = CartPage(page, locators)
    login_page = LoginPage(page, locators)

    try:
        # Open the home page
        login_page.open_home_page()
        
        # Add product 2 to the cart by clicking the Add to cart button 3 times and verify its details
        expected_product = cart_page.add_product_to_cart_by_clicks(product_id=2,click_count=3)
        cart_page.verify_product_in_cart(expected_product)
        take_screenshot_allure(page)
        
    except Exception as e:
        pytest.fail(f"Test failed: {str(e)}")
    
@allure.title("Scenario cart 06: Verify repeated Add to cart clicks add the expected quantity and persist after logout/login")
def test_scenario_cart_06(page, locator_data):
    """Verify that repeated Add to cart clicks add the expected quantity and that the cart contents persist after logging out and logging back in."""
    locators = locator_data["locators"]
    cart_page = CartPage(page, locators)
    login_page = LoginPage(page, locators)
    register_page = RegisterPage(page, locators)
    user_name = get_required_env("USER_NAME")
    email = get_required_env("EMAIL")
    password = get_required_env("PASSWORD")
    address = get_required_env("ADDRESS")

    try:
        # Register a new user 
        register_page.register(user_name, email, password, address)
        
        # Continue to the next page
        register_page.continue_login()
        
        # Add product 2 to the cart by clicking the Add to cart button 3 times and verify its details
        expected_product = cart_page.add_product_to_cart_by_clicks(product_id=2,click_count=3)
        cart_page.verify_product_in_cart(expected_product)
        take_screenshot_allure(page)
        
        # Logout the user and log back in to verify that the cart contents persist
        login_page.logout()
        login_page.login(email, password)
        cart_page.verify_product_in_cart(expected_product)
        take_screenshot_allure(page)
        
        # Delete the registered user account after the test
        register_page.delete_account()
        
    except Exception as e:
        pytest.fail(f"Test failed: {str(e)}")