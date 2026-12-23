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


@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        # Launch the Chromium browser
        headless = os.getenv("CI", "false").lower() == "true"
        browser = p.chromium.launch(headless=headless)

        # Create a new browser context
        context = browser.new_context()

        # Start Playwright tracing
        context.tracing.start(
            screenshots=True,
            snapshots=True,
            sources=True
        )

        # Create a new page
        page = context.new_page()

        yield page

        # Save the trace file after test execution
        context.tracing.stop(path="reports/trace.zip")

        # Close the browser context and browser
        context.close()
        browser.close()
