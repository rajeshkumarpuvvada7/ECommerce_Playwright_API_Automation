def test_full_page_screenshot(page):

    # Navigate to the application homepage
    page.goto("https://automationexercise.com/")

    # Capture a screenshot of the entire page
    page.screenshot(path="reports/full_page.png", full_page=True)

    # Verify the page title
    assert "Automation Exercise" in page.title()


def test_element_screenshot(page):

    # Navigate to the application homepage
    page.goto("https://automationexercise.com/")

    # Locate the header element
    header = page.locator("header")

    # Capture a screenshot of the header element
    header.screenshot(path="reports/header.png")

    # Verify the header is visible
    assert header.is_visible()