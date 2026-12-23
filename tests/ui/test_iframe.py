
def test_iframe_handling(page):

    # Navigate to iframe demo page
    page.goto("https://the-internet.herokuapp.com/iframe")

    # Identify the iframe using frame_locator()
    frame = page.frame_locator("#mce_0_ifr")

    # Locate the editor inside the iframe
    editor = frame.locator("body")

    # Enter text inside the iframe editor
    editor.fill("Learning Playwright iFrame handling")

    # Verify the entered text inside the iframe
    assert editor.inner_text() == "Learning Playwright iFrame handling"
