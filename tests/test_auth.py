import pytest
import requests

from conftest import BASE_URL


@pytest.mark.smoke
def test_login_returns_tokens(api):
    resp = api.post("/auth/login", json={"username": "emilys", "password": "emilyspass"})
    assert resp.status_code == 200
    body = resp.json()
    assert body["username"] == "emilys"
    assert body["accessToken"]
    assert body["refreshToken"]


def test_login_with_wrong_password(api):
    resp = api.post("/auth/login", json={"username": "emilys", "password": "not-the-password"})
    assert resp.status_code == 400
    assert resp.json()["message"] == "Invalid credentials"


def test_login_with_unknown_user(api):
    resp = api.post("/auth/login", json={"username": "nobody_here", "password": "x"})
    assert resp.status_code == 400


def test_me_with_valid_token(api, token):
    resp = api.get("/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 200
    assert resp.json()["username"] == "emilys"


def test_me_without_token_is_rejected():
    # plain requests call on purpose: the shared session keeps the login cookie
    resp = requests.get(BASE_URL + "/auth/me", timeout=10)
    assert resp.status_code in (401, 403)


def test_me_with_garbage_token_is_rejected():
    resp = requests.get(
        BASE_URL + "/auth/me", headers={"Authorization": "Bearer abc.def.ghi"}, timeout=10
    )
    # Found while testing: DummyJSON answers 500 here instead of 401. Logged as a bug
    # in docs/findings.md. Either way the token must not be accepted.
    assert resp.status_code >= 400
