def test_hover_over_element(page):
    # Navigate to the hover demo page
    page.goto("https://the-internet.herokuapp.com/hovers")

    # Locate the first user profile image
    first_user = page.locator(".figure").nth(0)

    # Hover the mouse over the first user profile
    first_user.hover()

    # Locate the profile name displayed after hovering
    profile_name = first_user.locator("h5")

    # Verify the profile name becomes visible
    assert profile_name.is_visible()

    # Verify the displayed profile name
    assert profile_name.inner_text() == "name: user1"
