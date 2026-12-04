import requests

BASE_URL = "https://api.practicesoftwaretesting.com"
HEADERS = {"Accept": "application/json"}


def get_first_product_id():
    r = requests.get(f"{BASE_URL}/products", headers=HEADERS, timeout=10)
    assert r.status_code == 200
    return r.json()["data"][0]["id"]


def test_add_product_to_cart(cart):
    print("cart id:", cart)
    product_id = get_first_product_id()

    r = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={"product_id": product_id, "quantity": 1},
        headers=HEADERS,
        timeout=10,
    )
    assert r.status_code == 200

    g = requests.get(f"{BASE_URL}/carts/{cart}", headers=HEADERS, timeout=10)
    assert g.status_code == 200
    product_ids = [item["product"]["id"] for item in g.json()["cart_items"]]
    assert product_id in product_ids


def test_missing_quantity_is_rejected(cart):
    print("cart id:", cart)
    product_id = get_first_product_id()

    r = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={"product_id": product_id},
        headers=HEADERS,
        timeout=10,
    )
    assert r.status_code == 422
    assert "quantity" in r.text.lower()