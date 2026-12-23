def test_double_click(page):
    # Navigate to the double-click demo page
    page.goto("https://testautomationpractice.blogspot.com/")

    # Locate the double-click button
    double_click_button = page.get_by_role("button", name="Copy Text")

    # Perform double-click action
    double_click_button.dblclick()

    # Locate the destination input field
    copied_text = page.locator("#field2")

    # Verify the text was copied after double-click
    assert copied_text.input_value() == "Hello World!"
