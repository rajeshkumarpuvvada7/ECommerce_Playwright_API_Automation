from utils.db_utils import Database


def test_validate_api_data_with_database(api_client):

    # Step 1: Get user data from API
    response = api_client.get("/users/1")

    assert response.status_code == 200

    api_user = response.json()

    # Step 2: Store API data in database
    db = Database()

    try:
        db.create_table()

        db.insert_user(
            api_user["id"],
            api_user["name"],
            api_user["email"]
        )

        # Step 3: Retrieve data from database
        db_user = db.get_user(api_user["id"])

        # Step 4: Compare API and database data
        assert db_user[0] == api_user["id"]
        assert db_user[1] == api_user["name"]
        assert db_user[2] == api_user["email"]

        print("API and Database data matched successfully")

    finally:
        db.close()