import requests

class BaseClient:
    def __init__(self):
        # JSONPlaceholder — самый надежный сайт для тестов
        self.base_url = "https://jsonplaceholder.typicode.com"

    def _post(self, endpoint, payload):
        return requests.post(f"{self.base_url}{endpoint}", json=payload)