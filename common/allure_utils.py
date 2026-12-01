from datetime import datetime

import allure
from playwright.sync_api import Page


def take_screenshot_allure(page: Page, name: str = "Evidence") -> None:
    if page is None:
        raise ValueError("A Playwright Page instance is required to capture a screenshot.")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot = page.screenshot(full_page=True)
    allure.attach(
        screenshot,
        name=f"{name}_{timestamp}",
        attachment_type=allure.attachment_type.PNG,
    )
    print(f"Screenshot captured: {name}_{timestamp}")
