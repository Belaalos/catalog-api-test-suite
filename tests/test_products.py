import pytest
from jsonschema import validate

PRODUCT_SCHEMA = {
    "type": "object",
    "required": ["id", "title", "price", "category"],
    "properties": {
        "id": {"type": "integer"},
        "title": {"type": "string"},
        "price": {"type": "number"},
        "category": {"type": "string"},
    },
}


@pytest.mark.smoke
def test_get_single_product(api):
    resp = api.get("/products/1")
    assert resp.status_code == 200
    assert resp.headers["Content-Type"].startswith("application/json")
    validate(resp.json(), PRODUCT_SCHEMA)
    assert resp.json()["id"] == 1


def test_list_respects_limit(api):
    resp = api.get("/products", params={"limit": 5})
    assert resp.status_code == 200
    body = resp.json()
    assert len(body["products"]) == 5
    assert body["limit"] == 5


def test_pagination_skip(api):
    first = api.get("/products", params={"limit": 3}).json()["products"]
    second = api.get("/products", params={"limit": 3, "skip": 3}).json()["products"]
    assert {p["id"] for p in first}.isdisjoint({p["id"] for p in second})


def test_search_returns_matching_products(api):
    resp = api.get("/products/search", params={"q": "phone"})
    assert resp.status_code == 200
    assert resp.json()["total"] > 0


def test_sort_by_price_ascending(api):
    resp = api.get("/products", params={"sortBy": "price", "order": "asc", "limit": 20})
    prices = [p["price"] for p in resp.json()["products"]]
    assert prices == sorted(prices)


def test_filter_by_category(api):
    resp = api.get("/products/category/smartphones")
    assert resp.status_code == 200
    assert all(p["category"] == "smartphones" for p in resp.json()["products"])


def test_unknown_product_returns_404(api):
    resp = api.get("/products/999999")
    assert resp.status_code == 404
    assert "not found" in resp.json()["message"].lower()


@pytest.mark.parametrize("product_id", [1, 10, 50])
def test_product_id_matches_request(api, product_id):
    assert api.get(f"/products/{product_id}").json()["id"] == product_id
