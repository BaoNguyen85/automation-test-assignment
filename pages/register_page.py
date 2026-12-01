from typing import Any, Mapping
from playwright.sync_api import Page
from pages.base_page import step_common, assert_common
from common.allure_utils import take_screenshot_allure
import allure

class RegisterPage:
    def __init__(self, page: Page, locators: Mapping[str, Any]):
        self.page = page
        self.locators = locators
        
    @allure.step("Register a new user")
    def register(self, user_name: str, email: str, password: str, address: str) -> None:
        """Register a new user with the provided username, email, password, and address."""
        common_locators = self.locators["function_common"]
        register_locators = self.locators["function_register"]
        url = self.locators["function_common"]["url_home"]
        
        # Open the home page and verify the welcome text
        step_common.open_url(self.page, url)
        assert_common.verify_text_visible(self.page, "Full-Fledged practice website for Automation Engineers")
        take_screenshot_allure(self.page)
        
        # Click the login link and verify the signup section is visible
        step_common.click_element_by_xpath(self.page, common_locators["xpath_login_link"])
        assert_common.verify_text_visible(self.page, "New User Signup!")
        take_screenshot_allure(self.page)
        
        # Fill in the signup form with the provided user details and submit
        step_common.fill_input_by_locator(self.page, register_locators["input_signup_name"], user_name)
        step_common.fill_input_by_locator(self.page, register_locators["input_signup_email"], email)
        step_common.click_element_by_locator(self.page, register_locators["button_signup"])
        
        # Fill in the registration form with additional details and submit
        step_common.click_element_by_locator(self.page, register_locators["input_gender"])
        step_common.fill_input_by_locator(self.page, register_locators["input_password"], password)
        step_common.select_dropdown_by_value(self.page, register_locators["select_day"], "1")
        step_common.select_dropdown_by_value(self.page, register_locators["select_month"], "1")
        step_common.select_dropdown_by_value(self.page, register_locators["select_year"], "2000")
        step_common.fill_input_by_locator(self.page, register_locators["input_first_name"], "dev")
        step_common.fill_input_by_locator(self.page, register_locators["input_last_name"], "test")
        step_common.fill_input_by_locator(self.page, register_locators["input_company"], "Test Company")
        step_common.fill_input_by_locator(self.page, register_locators["input_address"], address)
        step_common.fill_input_by_locator(self.page, register_locators["input_address2"], "321 Test Street")
        step_common.select_dropdown_by_value(self.page, register_locators["select_country"], "United States")
        step_common.fill_input_by_locator(self.page, register_locators["input_state"], "Ho Chi Minh")
        step_common.fill_input_by_locator(self.page, register_locators["input_city"], "Ho Chi Minh City")
        step_common.fill_input_by_locator(self.page, register_locators["input_zipcode"], "70000")
        step_common.fill_input_by_locator(self.page, register_locators["input_mobile_number"], "090123567")
        step_common.click_element_by_locator(self.page, register_locators["button_create_account"])
        
    @allure.step("Continue login after registration by clicking the continue button")
    def continue_login(self) -> None:
        """Continue to the next page after successful registration by clicking the continue button."""
        register_locators = self.locators["function_register"]
        step_common.click_element_by_locator(self.page, register_locators["xpath_continue_button"])

    @allure.step("Delete the registered user account")
    def delete_account(self) -> None:
        """Delete the registered user account and verify that it has been deleted."""
        register_locators = self.locators["function_register"]
        step_common.click_element_by_locator(self.page, register_locators["xpath_delete_account"])
        assert_common.verify_text_visible(self.page, "Account Deleted!")
        print("Account deleted successfully.")
        take_screenshot_allure(self.page)
        
    @allure.step("Register a new user with existing email")
    def register_with_existing_mail(self, user_name: str, email: str) -> None:
        """Register a new user with the provided username and email, expecting an existing email error."""
        common_locators = self.locators["function_common"]
        register_locators = self.locators["function_register"]
        
        step_common.click_element_by_xpath(self.page, common_locators["xpath_login_link"])
        assert_common.verify_text_visible(self.page, "New User Signup!")
        take_screenshot_allure(self.page)
        
        step_common.fill_input_by_locator(self.page, register_locators["input_signup_name"], user_name)
        step_common.fill_input_by_locator(self.page, register_locators["input_signup_email"], email)
        step_common.click_element_by_locator(self.page, register_locators["button_signup"])
        take_screenshot_allure(self.page)