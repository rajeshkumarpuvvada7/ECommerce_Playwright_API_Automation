def test_browser_navigation(page):

    # Navigate to the application homepage
    page.goto("https://automationexercise.com/")

    # Verify the homepage URL
    assert "automationexercise.com" in page.url

    # Navigate to the Products page
    page.get_by_role("link", name="Products").click()

    # Verify navigation to the Products page
    assert "products" in page.url

    # Navigate back to the previous page
    page.go_back()

    # Verify we returned to the homepage
    assert "automationexercise.com" in page.url

    # Navigate forward to the Products page
    page.go_forward()

    # Verify we returned to the Products page
    assert "products" in page.url

    # Reload the current page
    page.reload()

    # Verify the page title after reload
    assert "Automation Exercise" in page.title()