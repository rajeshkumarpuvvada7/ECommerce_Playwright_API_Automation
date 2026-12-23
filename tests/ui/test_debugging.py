def test_debugging_failed_test(page):
    # Navigate to the application homepage
    page.goto("https://automationexercise.com/")

    # Verify the correct page title
    assert page.title() == "Automation Exercise"
