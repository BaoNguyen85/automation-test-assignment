from typing import Any, Mapping
from playwright.sync_api import Page
from pages.base_page import step_common, assert_common
from common.allure_utils import take_screenshot_allure
import allure

class LoginPage:
    def __init__(self, page: Page, locators: Mapping[str, Any]):
        self.page = page
        self.locators = locators
        
    @allure.step("Open home page")
    def open_home_page(self) -> None:
        """Open the home page of the application."""
        url = self.locators["function_common"]["url_home"]
        step_common.open_url(self.page, url)
    
    @allure.step("Login with email '{email}' and password '{password}'")   
    def login(self, email: str, password: str) -> None:
        """Login with the provided email and password."""
        common_locators = self.locators["function_common"]
        url = self.locators["function_common"]["url_home"]
        
        step_common.open_url(self.page, url)
        assert_common.verify_text_visible(self.page, "Full-Fledged practice website for Automation Engineers")
        take_screenshot_allure(self.page)
        
        step_common.click_element_by_xpath(self.page, common_locators["xpath_login_link"])
        assert_common.verify_text_visible(self.page, "Login to your account")
        take_screenshot_allure(self.page)
        
        self.fill_form_and_login(email, password)
        
    @allure.step("Fill form login with email '{email}' and password '{password}'")   
    def fill_form_and_login(self, email: str, password: str) -> None:
        """Fill the login form with the provided email and password, then submit."""
        login_locators = self.locators["function_login"]
        
        step_common.fill_input_by_locator(self.page, login_locators["input_login_email"], email)
        print(f"Filled login form with email: {email}")
        step_common.fill_input_by_locator(self.page, login_locators["input_login_password"], password)
        print(f"Filled login form with password: {password}")
        step_common.click_element_by_locator(self.page, login_locators["button_login"])
        print(f"Clicked login button")
    
    @allure.step("Logout")
    def logout(self) -> None:
        """Logout from the application."""
        common_locators = self.locators["function_common"]
        step_common.click_element_by_locator(self.page, common_locators["xpath_logout_link"])
        
        


