def test_browser_launch(page):

    url = "https://automationexercise.com/"

    for attempt in range(3):
        try:
            page.goto(url, wait_until="domcontentloaded", timeout=60000)

            page.wait_for_function(
                "document.title.includes('Automation Exercise')",
                timeout=15000
            )
            break

        except Exception:
            if attempt == 2:
                raise

            page.wait_for_timeout(3000)

    assert "Automation Exercise" in page.title()