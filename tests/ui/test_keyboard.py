def test_keyboard_actions(page):
    # Navigate to the login page
    page.goto("https://the-internet.herokuapp.com/login")

    # Locate the username input field
    username = page.locator("#username")

    # Enter username using keyboard typing
    username.click()
    page.keyboard.type("tomsmith")

    # Press Tab to move to the password field
    page.keyboard.press("Tab")

    # Enter password using keyboard typing
    page.keyboard.type("SuperSecretPassword!")

    # Press Enter to submit the login form
    page.keyboard.press("Enter")

    # Verify successful login
    assert page.locator("#flash").inner_text().strip().startswith("You logged into a secure area!")
