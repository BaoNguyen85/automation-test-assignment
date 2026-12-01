from dataclasses import dataclass
from typing import Any, Mapping

import allure
from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError

from pages.base_page import assert_common, step_common


@dataclass(frozen=True)
class CartProduct:
    product_id: int
    name: str
    price: str
    quantity: int


class CartPage:
    def __init__(self, page: Page, locators: Mapping[str, Any]):
        self.page = page
        self.locators = locators

    def _get_cart_product_ids(self) -> list[str]:
        return self.page.locator("tr[id^='product-']").evaluate_all("(rows) => rows.map((row) => row.id)")
    
    @allure.step("Open cart page")
    def open_cart_page(self) -> None:
        """Open the cart page."""
        common_locators = self.locators["function_common"]
        step_common.click_element_by_locator(self.page, common_locators["xpath_cart_link"])

    @allure.step("Add product {product_id} with quantity {quantity} to cart")
    def add_product_to_cart(self, product_id: int, quantity: int = 1) -> CartProduct:
        """Add a product with a specified quantity to the cart and return its details."""
        if quantity < 1:
            raise ValueError("Product quantity must be at least 1.")

        cart_locators = self.locators["function_cart"]

        product_card = self.page.locator(cart_locators["css_product_card_by_id"].format(product_id=product_id)).first
        product_card.wait_for(state="visible")
        product_card.locator(cart_locators["css_product_detail_link"].format(product_id=product_id)).click()

        name = self.page.locator(cart_locators["css_product_detail_name"]).inner_text().strip()
        price = self.page.locator(cart_locators["css_product_detail_price"]).inner_text().strip()
        step_common.fill_input_by_locator(self.page, cart_locators["css_product_quantity"],str(quantity))

        product = CartProduct(product_id=product_id, name=name, price=price, quantity=quantity)

        step_common.click_element_by_locator(self.page, cart_locators["css_add_product_to_cart"])

        modal = self.page.locator("#cartModal.show")
        try:
            modal.wait_for(state="visible", timeout=2000)
        except PlaywrightTimeoutError:
            pass
        else:
            modal.locator(".close-modal").click()

        print(f"Added product {product_id} to cart: {product.name}, {product.price}")

        return product

    @allure.step("Add product {product_id} to cart with {click_count} button clicks")
    def add_product_to_cart_by_clicks(self, product_id: int, click_count: int) -> CartProduct:
        """Add a product by clicking its add-to-cart button repeatedly."""
        if click_count < 1:
            raise ValueError("Click count must be at least 1.")

        cart_locators = self.locators["function_cart"]
        product_card = self.page.locator(cart_locators["css_product_card_by_id"].format(product_id=product_id)).first
        product_card.wait_for(state="visible")
        product_card.locator(cart_locators["css_product_detail_link"].format(product_id=product_id)).click()

        name = self.page.locator(cart_locators["css_product_detail_name"]).inner_text().strip()
        price = self.page.locator(cart_locators["css_product_detail_price"]).inner_text().strip()

        for _ in range(click_count):
            step_common.click_element_by_locator(self.page,cart_locators["css_add_product_to_cart"])
            modal = self.page.locator("#cartModal.show")
            modal.wait_for(state="visible")
            modal.locator(".close-modal").click()
            self.page.locator("#cartModal").wait_for(state="hidden")

        product = CartProduct(product_id=product_id, name=name, price=price, quantity=click_count)
        print(
            f"Added product {product_id} with {click_count} button clicks: "
            f"{product.name}, {product.price}"
        )
        return product

    @allure.step("Delete product {product_id} from the cart")
    def delete_product_from_cart(self, product_id: int) -> None:
        """Delete a product from the cart and verify that it has been removed."""
        cart_locators = self.locators["function_cart"]
        
        self.open_cart_page()

        product_row = self.page.locator(cart_locators["css_cart_product_row"].format(product_id=product_id))
        product_row.wait_for(state="visible")
        product_ids_before = self._get_cart_product_ids()
        product_row.locator(cart_locators["css_cart_delete_button"]).click()
        product_row.wait_for(state="detached")
        print(f"Deleted product {product_id} from cart.")

        expected_product_ids = [
            current_id
            for current_id in product_ids_before
            if current_id != f"product-{product_id}"
        ]
        current_product_ids = self._get_cart_product_ids()
        assert current_product_ids == expected_product_ids, (
            f"Expected cart product IDs {expected_product_ids} after deleting "
            f"product-{product_id}, but found {current_product_ids}."
        )
        
    @allure.step("Verify product details in the cart")
    def verify_product_in_cart(self, product: CartProduct) -> None:
        """Verify that a specific product is present in the cart with the correct details."""
        cart_locators = self.locators["function_cart"]
        
        self.open_cart_page()

        product_row = self.page.locator(cart_locators["css_cart_product_row"].format(product_id=product.product_id))
        assert_common.verify_locator_text(product_row.locator(".cart_description h4 a"), product.name)
        assert_common.verify_locator_text(product_row.locator(".cart_price p"), product.price)
        assert_common.verify_locator_text(product_row.locator(".cart_quantity button"),str(product.quantity))
