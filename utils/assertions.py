def assert_status_code(response, expected_status_code):
    assert response.status_code == expected_status_code, (
        f"Expected status code {expected_status_code}, "
        f"but got {response.status_code}"
    )


def assert_response_key_exists(response_data, key):
    assert key in response_data, (
        f"Expected key '{key}' not found in response"
    )


def assert_response_not_empty(response_data):
    assert response_data, "API response is empty"