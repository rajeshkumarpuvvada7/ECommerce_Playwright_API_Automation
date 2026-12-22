import os
import pytest
from playwright.sync_api import sync_playwright
from utils.config import AUTOMATIONEXERCISE_BASE_URL


@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        headless = os.getenv("CI", "false").lower() == "true"
        browser = p.chromium.launch(headless=headless)

        page = browser.new_page()

        yield page

        browser.close()


from api.api_client import APIClient

BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.fixture
def api_client():
    return APIClient(BASE_URL)

@pytest.fixture
def automation_api_client():
    return APIClient(AUTOMATIONEXERCISE_BASE_URL)