def test_browser_launch(page):

    page.goto("https://automationexercise.com/")

    print(page.title())

    assert "Automation Exercise" in page.title()