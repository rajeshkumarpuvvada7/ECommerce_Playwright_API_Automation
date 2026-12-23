def test_browser_cookies(page):
    # Load a local HTML page for cookie testing
    page.set_content("<html><body><h1>Cookie Testing</h1></body></html>")

    # Add a sample cookie to the browser context
    page.context.add_cookies([
        {
            "name": "test_cookie",
            "value": "playwright_demo",
            "url": "http://localhost"
        }
    ])

    # Retrieve all browser cookies
    cookies = page.context.cookies()

    # Verify the added cookie exists
    test_cookie = next(
        cookie for cookie in cookies
        if cookie["name"] == "test_cookie"
    )

    assert test_cookie["value"] == "playwright_demo"

    # Delete all browser cookies
    page.context.clear_cookies()

    # Verify cookies are cleared
    assert page.context.cookies() == []