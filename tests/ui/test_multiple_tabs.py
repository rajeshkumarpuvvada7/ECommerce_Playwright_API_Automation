def test_multiple_tabs(page):

    # Navigate to a page containing a link that opens a new tab
    page.goto("https://the-internet.herokuapp.com/windows")

    # Wait for the new tab to open after clicking the link
    with page.context.expect_page() as new_page_info:
        page.get_by_text("Click Here").click()

    # Capture the newly opened tab
    new_page = new_page_info.value

    # Wait until the new tab finishes loading
    new_page.wait_for_load_state()

    # Verify the new tab content
    assert new_page.get_by_role("heading", name="New Window").is_visible()