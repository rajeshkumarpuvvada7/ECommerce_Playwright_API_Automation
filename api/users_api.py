class UsersAPI:

    def __init__(self, api_client):
        self.api_client = api_client

    def get_users(self):
        return self.api_client.get("/users")

    def get_user(self, user_id):
        return self.api_client.get(f"/users/{user_id}")

    def create_user(self, payload):
        return self.api_client.post("/users", json=payload)

    def update_user(self, user_id, payload):
        return self.api_client.put(
            f"/users/{user_id}",
            json=payload
        )

    def patch_user(self, user_id, payload):
        return self.api_client.patch(
            f"/users/{user_id}",
            json=payload
        )

    def delete_user(self, user_id):
        return self.api_client.delete(f"/users/{user_id}")

    def get_users_with_token(self, token):
        headers = {
            "Authorization": f"Bearer {token}"
        }

        return self.api_client.get(
            "/users",
            headers=headers
        )

