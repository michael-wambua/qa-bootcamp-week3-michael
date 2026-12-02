import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


def test_get_products_returns_200_and_positive_total():
    r = requests.get(f"{BASE_URL}/products", timeout=10)

    assert r.status_code == 200
    total = r.json()["total"]
    assert isinstance(total, int)
    assert total > 0


def test_first_product_has_name_and_price():
    r = requests.get(f"{BASE_URL}/products", timeout=10)

    assert r.status_code == 200
    first = r.json()["data"][0]
    assert first["name"]
    assert isinstance(first["price"], (int, float))
    assert first["price"] > 0