def test_right_click(page):
    # Navigate to the right-click demo page
    page.goto("https://swisnl.github.io/jQuery-contextMenu/demo.html")

    # Locate the right-click context menu element
    context_menu_button = page.locator(".context-menu-one")

    # Perform right-click action
    context_menu_button.click(button="right")

    # Locate the Edit option from the context menu
    edit_option = page.locator(".context-menu-item").filter(has_text="Edit")

    # Verify the Edit option is visible
    assert edit_option.is_visible()
