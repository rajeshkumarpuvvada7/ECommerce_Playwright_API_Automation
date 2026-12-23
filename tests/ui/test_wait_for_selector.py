def test_wait_for_selector(page):
    # Navigate to the application homepage
    page.goto("https://automationexercise.com/")

    # Wait until the Products link is visible
    page.wait_for_selector(
        'a[href="/products"]',
        state="visible"
    )

    # Verify the Products link is visible
    assert page.locator('a[href="/products"]').is_visible()
