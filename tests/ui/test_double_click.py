from playwright.sync_api import expect


def test_double_click(page):
    # Navigate to the double-click demo page
    page.goto(
        "https://testautomationpractice.blogspot.com/",
        wait_until="domcontentloaded",
        timeout=60000
    )

    # Locate the double-click button
    double_click_button = page.get_by_role("button", name="Copy Text")

    # Wait until the button is visible before performing the action
    expect(double_click_button).to_be_visible(timeout=30000)

    # Perform double-click action
    double_click_button.dblclick()

    # Locate the destination input field
    copied_text = page.locator("#field2")

    # Verify the copied text
    expect(copied_text).to_have_value("Hello World!", timeout=10000)
