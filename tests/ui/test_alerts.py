def test_accept_alert(page):
    # Navigate to the JavaScript alerts demo page
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    # Register an alert handler and accept the alert
    page.once("dialog", lambda dialog: dialog.accept())

    # Click the button that triggers the JavaScript alert
    page.get_by_role("button", name="Click for JS Alert").click()

    # Verify the alert result message
    assert page.locator("#result").inner_text() == "You successfully clicked an alert"


def test_accept_confirm_alert(page):
    # Navigate to the JavaScript alerts demo page
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    # Accept the confirmation dialog
    page.once("dialog", lambda dialog: dialog.accept())

    # Click the button that triggers the confirm dialog
    page.get_by_role("button", name="Click for JS Confirm").click()

    # Verify the confirmation result
    assert page.locator("#result").inner_text() == "You clicked: Ok"


def test_dismiss_confirm_alert(page):
    # Navigate to the JavaScript alerts demo page
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    # Dismiss the confirmation dialog
    page.once("dialog", lambda dialog: dialog.dismiss())

    # Click the button that triggers the confirm dialog
    page.get_by_role("button", name="Click for JS Confirm").click()

    # Verify the dismissal result
    assert page.locator("#result").inner_text() == "You clicked: Cancel"


def test_prompt_alert(page):
    # Navigate to the JavaScript alerts demo page
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    # Enter text in the prompt dialog and accept it
    page.once("dialog", lambda dialog: dialog.accept("Hello Playwright"))

    # Click the button that triggers the prompt dialog
    page.get_by_role("button", name="Click for JS Prompt").click()

    # Verify the entered text
    assert page.locator("#result").inner_text() == "You entered: Hello Playwright"
