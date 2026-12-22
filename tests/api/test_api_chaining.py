from utils.assertions import (
    assert_status_code,
    assert_response_not_empty
)


def test_get_user_posts(api_client):

    # First API call - Get user details
    user_response = api_client.get("/users/1")

    assert_status_code(user_response, 200)

    user_data = user_response.json()
    user_id = user_data["id"]

    print("User ID:", user_id)

    # Second API call - Get posts using user ID
    posts_response = api_client.get(
        "/posts",
        params={"userId": user_id}
    )

    assert_status_code(posts_response, 200)

    posts_data = posts_response.json()

    assert_response_not_empty(posts_data)

    for post in posts_data:
        assert post["userId"] == user_id

    print("Posts fetched successfully for user:", user_id)