import allure
from playwright.sync_api import Locator, Page, expect

class step_common:
    def open_url(page: Page, url: str) -> None:
        """Open a specified URL in the browser."""
        page.goto(url)

    @allure.step("Fill input field '{name}' with value: {value}")
    def fill_input_by_name(page: Page, name: str, value: str):
        """Fill input field using its name attribute."""
        page.locator(f"input[name='{name}']").fill(value)
        print(f"Filled input with name: {name}")

    @allure.step("Fill input field with locator '{locator}' and value: {value}")
    def fill_input_by_locator(page: Page, locator: str, value: str):
        """Fill an input field using a CSS selector or XPath locator."""
        page.locator(locator).fill(value)
        print(f"Filled input with locator: {locator}")

    @allure.step("Select dropdown option with value '{value}' using locator '{locator}'")
    def select_dropdown_by_value(page: Page, locator: str, value: str) -> None:
        """Select a dropdown option by its value attribute."""
        page.locator(locator).select_option(value=value)
        print(f"Selected dropdown option with value: {value}")

    @allure.step("Click by xpath: {xpath}")
    def click_element_by_xpath(page: Page, xpath: str):
        """Click an element identified by an XPath"""
        page.locator(xpath).click()
        print(f"Clicked element with xpath: {xpath}")
      
    @allure.step("Click element with locator: {locator}")  
    def click_element_by_locator(page: Page, locator: str):
        """Clicks an element by its exact text."""
        page.locator(locator).click()
        print(f"Clicked element with locator: {locator}")
        
class assert_common:
    @allure.step("Verify text '{text}' is visible on the page")
    def verify_text_visible(page: Page, text: str, timeout: int = 10000) -> bool:
        """Verify that specific text is visible on the page."""
        try:
            locator = page.get_by_text(text).filter(visible=True).first
            locator.wait_for(state="visible", timeout=timeout)
            print(f"Text '{text}' is visible.")
            return True
        except Exception as e:
            print(f"Text '{text}' not visible: {e}")
            return False

    @allure.step("Verify locator text equals '{expected_text}'")
    def verify_locator_text(locator: Locator, expected_text: str, timeout: int = 10000) -> None:
        """Verify that the text of a specific locator matches the expected text."""
        try:
            expect(locator).to_be_visible(timeout=timeout)
            print(f"Locator is visible, verifying text: {expected_text}")
            expect(locator).to_have_text(expected_text, timeout=timeout)
            print(f"Locator text verified successfully: {expected_text}")
            return True
        except Exception as e:
            print(f"Text '{expected_text}' not visible: {e}")
            return False

    @allure.step("Verify locator contains text '{expected_text}'")
    def verify_locator_contains_text(locator: Locator, expected_text: str, timeout: int = 10000) -> None:
        """Verify that the text of a specific locator contains the expected text."""
        try:
            expect(locator).to_be_visible(timeout=timeout)
            expect(locator).to_contain_text(expected_text, timeout=timeout)
            print(f"Locator contains expected text: {expected_text}")
            return True
        except Exception as e:
            print(f"Text '{expected_text}' not visible: {e}")
            return False
        
    @allure.step("Verify native required-field validation for locator {field_locator}")
    def verify_required_field_validation(page: Page, field_locator: str, expected_message: str | None = None) -> str:
        """Clear a field and verify its native HTML required-field validation."""
        locator = page.locator(field_locator)
        locator.fill("")
        result = locator.evaluate(
            """element => ({
                valueMissing: element.validity.valueMissing,
                validationMessage: element.validationMessage,
                isValid: element.reportValidity()
            })"""
        )
        assert result["valueMissing"], (
            "The field was not reported as missing by HTML5 validation."
        )
        assert not result["isValid"], (
            "The empty field unexpectedly passed HTML5 validation."
        )
        validation_message = result["validationMessage"]
        assert validation_message, (
            "The browser returned no validation message for the empty field."
        )
        if expected_message is not None:
            assert validation_message == expected_message, (
                f"Expected validation message {expected_message!r}, "
                f"but got {validation_message!r}."
            )

        return validation_message