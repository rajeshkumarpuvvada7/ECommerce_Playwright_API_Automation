def test_browser_cookies(page):

    # Navigate to the application homepage
    page.goto("https://automationexercise.com/")

    # Add a sample cookie to the browser context
    page.context.add_cookies([
        {
            "name": "test_cookie",
            "value": "playwright_demo",
            "url": "https://automationexercise.com"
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