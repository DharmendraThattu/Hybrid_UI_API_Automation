import requests

class APIClient:
    def __init__(self):
        self.headers = {
            "Content-Type": "application/json",
            "User-Agent": "QA-Automation"
        }

    def get(self, url):
        return requests.get(url, headers=self.headers)
