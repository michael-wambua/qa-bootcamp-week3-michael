import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


def get_first_product_id():
    r = requests.get(f"{BASE_URL}/products", timeout=10)
    assert r.status_code == 200
    return r.json()["data"][0]["id"]


def test_add_product_to_cart(cart):
    print("cart id:", cart)
    product_id = get_first_product_id()

    r = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={"product_id": product_id, "quantity": 1},
        timeout=10,
    )
    assert r.status_code == 200

    g = requests.get(f"{BASE_URL}/carts/{cart}", timeout=10)
    assert g.status_code == 200
    product_ids = [item["product"]["id"] for item in g.json()["cart_items"]]
    assert product_id in product_ids


def test_missing_quantity_is_rejected(cart):
    print("cart id:", cart)
    product_id = get_first_product_id()

    # Accept header: without it the API answers 302 (redirect) on a validation error.
    # allow_redirects=False: show the real status instead of following the redirect.
    r = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={"product_id": product_id},
        headers={"Accept": "application/json"},
        timeout=10,
        allow_redirects=False,
    )
    assert r.status_code == 422
    assert "quantity" in r.json()["errors"]