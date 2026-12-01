import pytest
import allure

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.register_page import RegisterPage
from pages.base_page import assert_common, step_common
from common.env_utils import get_required_env
from common.allure_utils import take_screenshot_allure

@allure.title("Scenario checkout 01 (TASK 4 — Checkout Flow): Proceed to checkout and place an order")
def test_scenario_checkout_01(page, locator_data):
    """Proceed to checkout and place an order."""
    locators = locator_data["locators"]
    cart_page = CartPage(page, locators)
    checkout_page = CheckoutPage(page, locators)
    register_page = RegisterPage(page, locators)
    user_name = get_required_env("USER_NAME")
    email = get_required_env("EMAIL")
    password = get_required_env("PASSWORD")
    address = get_required_env("ADDRESS")
    
    try:
        # Register a new user
        register_page.register(user_name,email,password,address)
        register_page.continue_login()

        # Add a product to the cart and verify it appears in the cart
        expected_product = cart_page.add_product_to_cart(product_id=2, quantity=3)
        cart_page.verify_product_in_cart(expected_product)
        take_screenshot_allure(page)

        # Proceed to checkout, verify the address
        checkout_page.proceed_to_checkout()
        checkout_page.verify_address(address)
        take_screenshot_allure(page)
        
        # Place an order and verify the order confirmation
        checkout_page.place_order()
        
        # Delete the registered user account after the test
        register_page.delete_account()
        
    except Exception as e:
        pytest.fail(f"Test failed: {str(e)}")
    
@allure.title("Scenario checkout 02: Place an order with Name on Card empty and verify native validation")
def test_scenario_checkout_02(page, locator_data):
    """Place an order with Name on Card empty and verify native validation."""
    locators = locator_data["locators"]
    checkout_locators = locators["function_checkout"]
    cart_page = CartPage(page, locators)
    checkout_page = CheckoutPage(page, locators)
    register_page = RegisterPage(page, locators)
    user_name = get_required_env("USER_NAME")
    email = get_required_env("EMAIL")
    password = get_required_env("PASSWORD")
    address = get_required_env("ADDRESS")
    
    try:
        # Register a new user
        register_page.register(user_name,email,password,address)
        register_page.continue_login()

        # Add a product to the cart and verify it appears in the cart
        expected_product = cart_page.add_product_to_cart(product_id=2, quantity=3)
        cart_page.verify_product_in_cart(expected_product)
        take_screenshot_allure(page)

        # Proceed to checkout, verify the address
        checkout_page.proceed_to_checkout()
        checkout_page.verify_address(address)
        take_screenshot_allure(page)
        
        # Place an order with Name on Card empty and verify native validation
        step_common.click_element_by_locator(page, checkout_locators["xpath_place_order_link"])
        step_common.click_element_by_locator(page, checkout_locators["button_pay"])
        assert_common.verify_required_field_validation(page, checkout_locators["input_name_on_card"])
        take_screenshot_allure(page)
        
        # Delete the registered user account after the test
        register_page.delete_account()
        
    except Exception as e:
        pytest.fail(f"Test failed: {str(e)}")
        
@allure.title("Scenario checkout 03: Place an order with Card Number empty and verify native validation")
def test_scenario_checkout_03(page, locator_data):
    """Place an order with Card Number empty and verify native validation."""
    locators = locator_data["locators"]
    checkout_locators = locators["function_checkout"]
    cart_page = CartPage(page, locators)
    checkout_page = CheckoutPage(page, locators)
    register_page = RegisterPage(page, locators)
    user_name = get_required_env("USER_NAME")
    email = get_required_env("EMAIL")
    password = get_required_env("PASSWORD")
    address = get_required_env("ADDRESS")
    
    try:
        # Register a new user
        register_page.register(user_name,email,password,address)
        register_page.continue_login()

        # Add a product to the cart and verify it appears in the cart
        expected_product = cart_page.add_product_to_cart(product_id=2, quantity=3)
        cart_page.verify_product_in_cart(expected_product)
        take_screenshot_allure(page)

        # Proceed to checkout, verify the address
        checkout_page.proceed_to_checkout()
        checkout_page.verify_address(address)
        take_screenshot_allure(page)
        
        # Place an order with Card Number empty and verify native validation
        step_common.click_element_by_locator(page, checkout_locators["xpath_place_order_link"])
        step_common.fill_input_by_locator(page, checkout_locators["input_name_on_card"], "abc")
        step_common.click_element_by_locator(page, checkout_locators["button_pay"])
        assert_common.verify_required_field_validation(page, checkout_locators["input_card_number"])
        take_screenshot_allure(page)
        
        # Delete the registered user account after the test
        register_page.delete_account()
        
    except Exception as e:
        pytest.fail(f"Test failed: {str(e)}")
        
@allure.title("Scenario checkout 04: Place an order with CVC empty and verify native validation")
def test_scenario_checkout_04(page, locator_data):
    """Place an order with CVC empty and verify native validation."""
    locators = locator_data["locators"]
    checkout_locators = locators["function_checkout"]
    cart_page = CartPage(page, locators)
    checkout_page = CheckoutPage(page, locators)
    register_page = RegisterPage(page, locators)
    user_name = get_required_env("USER_NAME")
    email = get_required_env("EMAIL")
    password = get_required_env("PASSWORD")
    address = get_required_env("ADDRESS")
    
    try:
        # Register a new user
        register_page.register(user_name,email,password,address)
        register_page.continue_login()

        # Add a product to the cart and verify it appears in the cart
        expected_product = cart_page.add_product_to_cart(product_id=2, quantity=3)
        cart_page.verify_product_in_cart(expected_product)
        take_screenshot_allure(page)

        # Proceed to checkout, verify the address
        checkout_page.proceed_to_checkout()
        checkout_page.verify_address(address)
        take_screenshot_allure(page)
        
        # Place an order with CVC empty and verify native validation
        step_common.click_element_by_locator(page, checkout_locators["xpath_place_order_link"])
        step_common.fill_input_by_locator(page, checkout_locators["input_name_on_card"], "abc")
        step_common.fill_input_by_locator(page, checkout_locators["input_card_number"], "123456")
        step_common.click_element_by_locator(page, checkout_locators["button_pay"])
        assert_common.verify_required_field_validation(page, checkout_locators["input_cvc"])
        take_screenshot_allure(page)
        
        # Delete the registered user account after the test
        register_page.delete_account()
        
    except Exception as e:
        pytest.fail(f"Test failed: {str(e)}")
        
@allure.title("Scenario checkout 05: Place an order with expiry month empty and verify native validation")
def test_scenario_checkout_05(page, locator_data):
    """Place an order with expiry month empty and verify native validation."""
    locators = locator_data["locators"]
    checkout_locators = locators["function_checkout"]
    cart_page = CartPage(page, locators)
    checkout_page = CheckoutPage(page, locators)
    register_page = RegisterPage(page, locators)
    user_name = get_required_env("USER_NAME")
    email = get_required_env("EMAIL")
    password = get_required_env("PASSWORD")
    address = get_required_env("ADDRESS")
    
    try:
        # Register a new user
        register_page.register(user_name,email,password,address)
        register_page.continue_login()

        # Add a product to the cart and verify it appears in the cart
        expected_product = cart_page.add_product_to_cart(product_id=2, quantity=3)
        cart_page.verify_product_in_cart(expected_product)
        take_screenshot_allure(page)

        # Proceed to checkout, verify the address
        checkout_page.proceed_to_checkout()
        checkout_page.verify_address(address)
        take_screenshot_allure(page)
        
        # Place an order with expiry month empty and verify native validation
        step_common.click_element_by_locator(page, checkout_locators["xpath_place_order_link"])
        step_common.fill_input_by_locator(page, checkout_locators["input_name_on_card"], "abc")
        step_common.fill_input_by_locator(page, checkout_locators["input_card_number"], "123456")
        step_common.fill_input_by_locator(page, checkout_locators["input_cvc"], "789")
        step_common.click_element_by_locator(page, checkout_locators["button_pay"])
        assert_common.verify_required_field_validation(page, checkout_locators["input_expiry_month"])
        take_screenshot_allure(page)
        
        # Delete the registered user account after the test
        register_page.delete_account()
        
    except Exception as e:
        pytest.fail(f"Test failed: {str(e)}")
        
@allure.title("Scenario checkout 06: Place an order with expiry year empty and verify native validation")
def test_scenario_checkout_06(page, locator_data):
    """Place an order with expiry year empty and verify native validation."""
    locators = locator_data["locators"]
    checkout_locators = locators["function_checkout"]
    cart_page = CartPage(page, locators)
    checkout_page = CheckoutPage(page, locators)
    register_page = RegisterPage(page, locators)
    user_name = get_required_env("USER_NAME")
    email = get_required_env("EMAIL")
    password = get_required_env("PASSWORD")
    address = get_required_env("ADDRESS")
    
    try:
        # Register a new user
        register_page.register(user_name,email,password,address)
        register_page.continue_login()

        # Add a product to the cart and verify it appears in the cart
        expected_product = cart_page.add_product_to_cart(product_id=2, quantity=3)
        cart_page.verify_product_in_cart(expected_product)
        take_screenshot_allure(page)

        # Proceed to checkout, verify the address
        checkout_page.proceed_to_checkout()
        checkout_page.verify_address(address)
        take_screenshot_allure(page)
        
        # Place an order with expiry year empty and verify native validation
        step_common.click_element_by_locator(page, checkout_locators["xpath_place_order_link"])
        step_common.fill_input_by_locator(page, checkout_locators["input_name_on_card"], "abc")
        step_common.fill_input_by_locator(page, checkout_locators["input_card_number"], "123456")
        step_common.fill_input_by_locator(page, checkout_locators["input_cvc"], "789")
        step_common.fill_input_by_locator(page, checkout_locators["input_expiry_month"], "12")
        step_common.click_element_by_locator(page, checkout_locators["button_pay"])
        assert_common.verify_required_field_validation(page, checkout_locators["input_expiry_year"])
        take_screenshot_allure(page)
        
        # Delete the registered user account after the test
        register_page.delete_account()
        
    except Exception as e:
        pytest.fail(f"Test failed: {str(e)}")