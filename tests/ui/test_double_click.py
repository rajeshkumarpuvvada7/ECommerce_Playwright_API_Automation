from playwright.sync_api import expect


def test_double_click(page):
    # Load a local HTML page for double-click testing
    page.set_content("""
        <html>
            <body>
                <button ondblclick="document.getElementById('field2').value='Hello World!'">
                    Copy Text
                </button>

                <input id="field2" type="text">
            </body>
        </html>
    """)

    # Locate the double-click button
    double_click_button = page.get_by_role("button", name="Copy Text")

    # Perform double-click action
    double_click_button.dblclick()

    # Locate the destination input field
    copied_text = page.locator("#field2")

    # Verify the copied text
    expect(copied_text).to_have_value("Hello World!")