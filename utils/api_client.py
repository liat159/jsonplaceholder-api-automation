import requests
from config import BASE_URL

class APIClient:
    @staticmethod
    def get(endpoint, params=None):
        url = f"{BASE_URL}{endpoint}"
        print(f"[GET] {url}")
        return requests.get(url, params=params)

    @staticmethod
    def post(endpoint, payload=None):
        url = f"{BASE_URL}{endpoint}"
        print(f"[POST] {url}")
        return requests.post(url, json=payload)

    @staticmethod
    def put(endpoint, payload=None):
        url = f"{BASE_URL}{endpoint}"
        print(f"[PUT] {url}")
        return requests.put(url, json=payload)

    @staticmethod
    def delete(endpoint):
        url = f"{BASE_URL}{endpoint}"
        print(f"[DELETE] {url}")
        return requests.delete(url)
