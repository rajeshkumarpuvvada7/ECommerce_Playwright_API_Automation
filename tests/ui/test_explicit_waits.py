def test_explicit_wait(page):

    # Navigate to the application homepage
    page.goto("https://automationexercise.com/")

    # Locate the Products link
    products_link = page.get_by_role("link", name="Products")

    # Wait until the Products link becomes visible
    products_link.wait_for(state="visible")

    # Click the Products link
    products_link.click()

    # Locate the search input
    search_input = page.get_by_placeholder("Search Product")

    # Wait until the search input becomes visible
    search_input.wait_for(state="visible")

    # Verify the search input is visible
    assert search_input.is_visible()