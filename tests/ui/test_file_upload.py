def test_file_upload(page):

    # Navigate to the file upload demo page
    page.goto("https://the-internet.herokuapp.com/upload")

    # Define the file path to upload
    file_path = "testdata/users.json"

    # Locate the file input and upload the file
    page.locator("#file-upload").set_input_files(file_path)

    # Click the upload button
    page.locator("#file-submit").click()

    # Verify the uploaded file name
    assert page.locator("#uploaded-files").inner_text() == "users.json"