class AuthAPI:

    def __init__(self, api_client):
        self.api_client = api_client

    def get_users(self):
        return self.api_client.get("/users")