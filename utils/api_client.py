import requests
from config import BASE_URL
from urllib3.util.retry import Retry
from requests.adapters import HTTPAdapter

class APIClient:
    session = requests.Session()
    headers = {"Content-Type": "application/json"}

    # retries
    retries = Retry(total=3, backoff_factor=0.3, status_forcelist=[500, 502, 503, 504])
    adapter = HTTPAdapter(max_retries=retries)
    session.mount("https://", adapter)
    session.mount("http://", adapter)

    @staticmethod
    def get(endpoint, params=None, headers=None):
        url = f"{BASE_URL}{endpoint}"
        print(f"[GET] {url}")
        return APIClient.session.get(url, params=params, headers=headers or APIClient.headers, timeout=5)

    @staticmethod
    def post(endpoint, payload=None, headers=None):
        url = f"{BASE_URL}{endpoint}"
        print(f"[POST] {url}")
        return APIClient.session.post(url, json=payload, headers=headers or APIClient.headers, timeout=5)

    @staticmethod
    def put(endpoint, payload=None, headers=None):
        url = f"{BASE_URL}{endpoint}"
        print(f"[PUT] {url}")
        return APIClient.session.put(url, json=payload, headers=headers or APIClient.headers, timeout=5)

    @staticmethod
    def delete(endpoint, headers=None):
        url = f"{BASE_URL}{endpoint}"
        print(f"[DELETE] {url}")
        return APIClient.session.delete(url, headers=headers or APIClient.headers, timeout=5)
