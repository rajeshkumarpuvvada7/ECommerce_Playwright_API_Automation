def test_drag_and_drop(page):
    # Navigate to the drag-and-drop demo page
    page.goto("https://the-internet.herokuapp.com/drag_and_drop")

    # Locate the source and target elements
    source = page.locator("#column-a")
    target = page.locator("#column-b")

    # Perform drag-and-drop operation
    source.drag_to(target)

    # Verify the columns have exchanged their positions
    assert source.inner_text() == "B"
    assert target.inner_text() == "A"
