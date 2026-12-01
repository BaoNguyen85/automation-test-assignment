from dataclasses import dataclass
import os
from pathlib import Path
import re
from typing import Any

import pytest
from dotenv import load_dotenv
from playwright.sync_api import BrowserContext, Page, Route, expect

from config_loader import load_json_data
from pages.login_page import LoginPage

load_dotenv(Path(__file__).resolve().parent / ".env")

AD_URL_PATTERN = re.compile(
    r"^https?://(?:(?:[\w-]+\.)*googlesyndication\.com|"
    r"(?:[\w-]+\.)*doubleclick\.net|"
    r"(?:[\w-]+\.)*googleadservices\.com|"
    r"adservice\.google\.[\w.]+)(?:[:/]|$)",
    re.IGNORECASE,
)


def _abort_ad_request(route: Route) -> None:
    route.abort()


def _close_ad_popup(popup: Page) -> None:
    popup.close()


@dataclass
class BrowserSession:
    page: Page
    context: BrowserContext


@pytest.fixture(scope="session")
def locator_data() -> dict[str, Any]:
    return load_json_data("data/locators.json")


@pytest.fixture(autouse=True)
def block_advertisements(page: Page) -> None:
    page.route(AD_URL_PATTERN, _abort_ad_request)
    page.on("popup", _close_ad_popup)


@pytest.fixture
def app_page(page: Page, locator_data: dict[str, Any]) -> Page:
    base_url = (
        os.getenv("BASE_URL")
        or locator_data["locators"]["function_common"]["url_home"]
    )
    page.goto(base_url)
    return page


@pytest.fixture
def open_app_and_login(page: Page, locator_data: dict[str, Any]) -> BrowserSession:
    locators = locator_data["locators"]
    email = os.getenv("EMAIL")
    password = os.getenv("PASSWORD")
    if not email or not password:
        raise RuntimeError(
            "EMAIL and PASSWORD must be set in the .env file to log in."
        )

    login_page = LoginPage(page, locators)
    login_page.login(email, password)

    home_url = locators["function_common"]["url_home"].rstrip("/") + "/"
    expect(page).to_have_url(home_url)
    expect(
        page.locator(locators["function_common"]["xpath_logout_link"])
    ).to_be_visible()

    return BrowserSession(page=page, context=page.context)