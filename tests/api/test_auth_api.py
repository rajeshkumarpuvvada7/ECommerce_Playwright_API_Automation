import json
from pathlib import Path
from jsonschema import validate
from api.users_api import UsersAPI


def test_get_users(api_client):
    response = api_client.get("/users")

    # Status code validation
    assert response.status_code == 200

    # Response validation
    users = response.json()

    assert isinstance(users, list)
    assert len(users) == 10

    # First user validation
    assert users[0]["id"] == 1
    assert users[0]["name"] == "Leanne Graham"
    assert "email" in users[0]


def test_get_invalid_user(api_client):
    response = api_client.get("/users/999")

    assert response.status_code == 404


def test_create_user(api_client):
    users_api = UsersAPI(api_client)

    payload = {
        "name": "Rajesh",
        "username": "rajesh123",
        "email": "rajesh@gmail.com"
    }

    response = users_api.create_user(payload)

    # Status code validation
    assert response.status_code == 201

    # Response body validation
    response_data = response.json()

    assert response_data["name"] == "Rajesh"
    assert response_data["username"] == "rajesh123"
    assert response_data["email"] == "rajesh@gmail.com"
    assert "id" in response_data


def test_update_user(api_client):
    users_api = UsersAPI(api_client)

    payload = {
        "name": "Rajesh Updated",
        "username": "rajesh_updated",
        "email": "rajesh_updated@gmail.com"
    }

    response = users_api.update_user(1, payload)

    # Status code validation
    assert response.status_code == 200

    # Response validation
    response_data = response.json()

    assert response_data["id"] == 1
    assert response_data["name"] == "Rajesh Updated"
    assert response_data["username"] == "rajesh_updated"
    assert response_data["email"] == "rajesh_updated@gmail.com"


def test_patch_user(api_client):
    users_api = UsersAPI(api_client)

    payload = {
        "name": "Rajesh New Name"
    }

    response = users_api.patch_user(1, payload)

    # Status code validation
    assert response.status_code == 200

    # Response validation
    response_data = response.json()

    assert response_data["id"] == 1
    assert response_data["name"] == "Rajesh New Name"


def test_delete_user(api_client):
    users_api = UsersAPI(api_client)

    response = users_api.delete_user(1)

    # Status code validation
    assert response.status_code == 200


import pytest


@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_get_user_by_id(api_client, user_id):
    response = api_client.get(f"/users/{user_id}")

    assert response.status_code == 200

    user = response.json()

    assert user["id"] == user_id
    assert "name" in user
    assert "email" in user


def test_get_user_schema_validation(api_client):
    users_api = UsersAPI(api_client)

    response = users_api.get_user(1)

    assert response.status_code == 200

    # Load JSON schema
    schema_path = (
            Path(__file__).parents[2]
            / "testdata"
            / "schemas"
            / "user_schema.json"
    )

    with open(schema_path, "r") as file:
        schema = json.load(file)

    # Validate API response against schema
    validate(
        instance=response.json(),
        schema=schema
    )


def test_get_users_with_bearer_token(api_client):
    users_api = UsersAPI(api_client)

    token = "dummy_access_token"

    response = users_api.get_users_with_token(token)

    assert response.status_code == 200
    assert len(response.json()) == 10


def test_get_users_response_time(api_client):
    response = api_client.get("/users")

    assert response.status_code == 200

    response_time = response.elapsed.total_seconds()

    print(f"API Response Time: {response_time} seconds")

    assert response_time < 2.0


def test_get_users_response_headers(api_client):

    response = api_client.get("/users")

    assert response.status_code == 200

    headers = response.headers

    print("Response Headers:", headers)

    assert "Content-Type" in headers
    assert "application/json" in headers["Content-Type"]

