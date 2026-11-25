# DummyJSON does not really save writes, it just echoes a realistic response.
# So these tests check what the API returns, not what is stored.


def test_get_cart_has_products_and_totals(api):
    resp = api.get("/carts/1")
    assert resp.status_code == 200
    cart = resp.json()
    assert cart["products"]
    assert cart["totalProducts"] == len(cart["products"])


def test_add_cart_returns_new_id(api):
    payload = {"userId": 1, "products": [{"id": 144, "quantity": 4}, {"id": 98, "quantity": 1}]}
    resp = api.post("/carts/add", json=payload)
    assert resp.status_code in (200, 201)
    body = resp.json()
    assert body["id"]
    assert len(body["products"]) == 2


def test_update_cart_echoes_changes(api):
    resp = api.put("/carts/1", json={"merge": True, "products": [{"id": 1, "quantity": 2}]})
    assert resp.status_code == 200
    assert resp.json()["id"] == 1


def test_delete_cart_marks_deleted(api):
    resp = api.delete("/carts/1")
    assert resp.status_code == 200
    body = resp.json()
    assert body["isDeleted"] is True
    assert "deletedOn" in body


def test_user_carts(api):
    resp = api.get("/carts/user/6")
    assert resp.status_code == 200
    assert all(c["userId"] == 6 for c in resp.json()["carts"])
