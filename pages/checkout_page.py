from typing import Any, Mapping
from playwright.sync_api import Page
from pages.base_page import step_common, assert_common
from pages.cart_page import CartPage
from common.allure_utils import take_screenshot_allure
import allure

class CheckoutPage:
    def __init__(self, page: Page, locators: Mapping[str, Any]):
        self.page = page
        self.locators = locators
    
    @allure.step("Proceed to checkout ")   
    def proceed_to_checkout(self) -> None:
        """Proceed to the checkout page."""
        checkout_locators = self.locators["function_checkout"]
        step_common.click_element_by_locator(self.page, checkout_locators["xpath_checkout_link"])
        print("Proceeded to checkout page")

    @allure.step("Verify the address appears in delivery and billing details")
    def verify_address(self, address: str) -> None:
        """Verify that the provided address appears in both delivery and billing details."""
        checkout_locators = self.locators["function_checkout"]
        assert_common.verify_locator_contains_text(self.page.locator(checkout_locators["css_delivery_address"]), address)
        assert_common.verify_locator_contains_text(self.page.locator(checkout_locators["css_billing_address"]), address)
        print("Verified address in delivery and billing details")

    @allure.step("Place an order")   
    def place_order(self) -> None:
        """Place an order by filling in the payment details and confirming the order."""
        checkout_locators = self.locators["function_checkout"]
        print("Placing order")
        step_common.click_element_by_locator(self.page, checkout_locators["xpath_place_order_link"])
        step_common.fill_input_by_locator(self.page, checkout_locators["input_name_on_card"], "abc")
        step_common.fill_input_by_locator(self.page, checkout_locators["input_card_number"], "123456")
        step_common.fill_input_by_locator(self.page, checkout_locators["input_cvc"], "789")
        step_common.fill_input_by_locator(self.page, checkout_locators["input_expiry_month"], "12")
        step_common.fill_input_by_locator(self.page, checkout_locators["input_expiry_year"], "2026")
        step_common.click_element_by_locator(self.page, checkout_locators["button_pay"])
        print("Order placed")
        assert_common.verify_text_visible(self.page, "Order Placed!")
        take_screenshot_allure(self.page)
        
        


