from playwright.sync_api import expect


def test_playwright_assertions(page):

    # Navigate to the application homepage
    page.goto("https://automationexercise.com/")

    # Verify the page title
    expect(page).to_have_title("Automation Exercise")

    # Locate the Products link
    products_link = page.get_by_role("link", name="Products")

    # Verify the Products link is visible
    expect(products_link).to_be_visible()

    # Navigate to the Products page
    products_link.click()

    # Locate the search input
    search_input = page.get_by_placeholder("Search Product")

    # Verify the search input is visible and enabled
    expect(search_input).to_be_visible()
    expect(search_input).to_be_enabled()