import sqlite3
from pathlib import Path

import pytest
import requests

BASE_URL = "https://api.practicesoftwaretesting.com"
DB_PATH = Path(__file__).resolve().parent.parent / "data" / "shop.db"
HEADERS = {"Accept": "application/json"}


@pytest.fixture
def cart():
    r = requests.post(f"{BASE_URL}/carts", headers=HEADERS, timeout=10)
    assert r.status_code == 201
    cart_id = r.json()["id"]

    yield cart_id

    requests.delete(f"{BASE_URL}/carts/{cart_id}", headers=HEADERS, timeout=10)


@pytest.fixture
def db():
    # mode=ro opens the file read-only, so a test cannot change the data
    conn = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)

    yield conn

    conn.close()