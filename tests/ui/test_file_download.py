def test_file_download(page):

    # Navigate to the file download demo page
    page.goto("https://the-internet.herokuapp.com/download")

    # Wait for the download event and click a downloadable file
    with page.expect_download() as download_info:
        page.get_by_text("some-file.txt").click()

    # Capture the download object
    download = download_info.value

    # Save the downloaded file into the reports folder
    download.save_as("reports/some-file.txt")

    # Verify the downloaded file name
    assert download.suggested_filename == "some-file.txt"