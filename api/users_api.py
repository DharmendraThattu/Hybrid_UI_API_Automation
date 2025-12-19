from utils.api_client import APIClient

BASE_URL = "https://jsonplaceholder.typicode.com"

class UsersAPI:
    def __init__(self):
        self.client = APIClient()

    def get_users(self):
        return self.client.get(f"{BASE_URL}/users")
