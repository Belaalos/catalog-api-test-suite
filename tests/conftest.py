import pytest
import requests

BASE_URL = "https://dummyjson.com"


class Api:
    """Small wrapper so every test uses the same base url and timeout."""

    def __init__(self):
        self.session = requests.Session()

    def get(self, path, **kwargs):
        return self.session.get(BASE_URL + path, timeout=10, **kwargs)

    def post(self, path, **kwargs):
        return self.session.post(BASE_URL + path, timeout=10, **kwargs)

    def put(self, path, **kwargs):
        return self.session.put(BASE_URL + path, timeout=10, **kwargs)

    def delete(self, path, **kwargs):
        return self.session.delete(BASE_URL + path, timeout=10, **kwargs)


@pytest.fixture(scope="session")
def api():
    return Api()


@pytest.fixture(scope="session")
def token(api):
    resp = api.post("/auth/login", json={"username": "emilys", "password": "emilyspass"})
    assert resp.status_code == 200
    return resp.json()["accessToken"]
