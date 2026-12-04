import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


def test_get_products_returns_200_and_positive_total():
    r = requests.get(f"{BASE_URL}/products", timeout=10)

    assert r.status_code == 200
    total = r.json()["total"]
    assert isinstance(total, int)
    assert total > 0


def test_all_products_on_page_have_name_and_positive_price():
    r = requests.get(f"{BASE_URL}/products", timeout=10)

    assert r.status_code == 200
    products = r.json()["data"]
    assert products, "the page has no products"

    bad = [
        p.get("id")
        for p in products
        if not p.get("name")
        or not isinstance(p.get("price"), (int, float))
        or p["price"] <= 0
    ]
    assert bad == [], f"{len(bad)} of {len(products)} products have no name or a non-positive price: {bad}"