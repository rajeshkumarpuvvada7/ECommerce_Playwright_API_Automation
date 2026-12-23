def test_local_storage(page):

    # Navigate to the application homepage
    page.goto("https://automationexercise.com/")

    # Store sample data in browser local storage
    page.evaluate("""
        localStorage.setItem("username", "Rajesh")
    """)

    # Retrieve the stored username
    username = page.evaluate("""
        localStorage.getItem("username")
    """)

    # Verify the stored value
    assert username == "Rajesh"

    # Remove the stored username
    page.evaluate("""
        localStorage.removeItem("username")
    """)

    # Verify the username is removed
    assert page.evaluate("localStorage.getItem('username')") is None

def test_session_storage(page):

    # Navigate to the application homepage
    page.goto("https://automationexercise.com/")

    # Store sample data in session storage
    page.evaluate("""
        sessionStorage.setItem("session_user", "Rajesh")
    """)

    # Retrieve the stored session user
    session_user = page.evaluate("""
        sessionStorage.getItem("session_user")
    """)

    # Verify the stored value
    assert session_user == "Rajesh"

    # Remove the session user
    page.evaluate("""
        sessionStorage.removeItem("session_user")
    """)

    # Verify the session user is removed
    assert page.evaluate("sessionStorage.getItem('session_user')") is None

