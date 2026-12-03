# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest tests. `test_setup.py` checks your environment is ready. |

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Mac or Linux:

```bash
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
pytest
```

You should see `1 passed`. Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```

## Day 12: SQL and Python basics

| Path | What it does |
|---|---|
| `sql/data-quality.sql` | Five read-only queries that check data rules on `data/shop.db`, plus a stretch query for order totals. Each query has a comment naming its rule. |
| `python_basics/` | Practice files from the Python video: `dictionaries.py`, `functions.py`, `conditionals.py`, `none_values.py`. |
| `src/profile_validator.py` | Python port of the Week 2 TypeScript `profile-validator.ts`. `is_notified(user)` returns the notifications value, or `False` when `settings` or `notifications` is missing. |

### How to run

Run the SQL checks (read-only, nothing in the database changes):

```bash
sqlite3 -readonly data/shop.db < sql/data-quality.sql
```

Run the validator. Expected output: `True`, `False`, `False`, `False`.

```bash
python src/profile_validator.py
```

Run a practice file:

```bash
python python_basics/dictionaries.py
```
## Day 13: pytest and API tests

| Path | What it covers |
|---|---|
| `tests/conftest.py` | Fixtures: `cart` (creates a cart through the API and deletes it afterwards) and `db` (opens `data/shop.db` read-only and closes it afterwards). |
| `tests/test_pytest_basics.py` | Code-along from the pytest video: assertions, `pytest.raises`, parametrize. |
| `tests/test_profile_validator.py` | `is_notified` in `src/profile_validator.py`: four cases, as individual tests and as one parametrized test. |
| `tests/test_api.py` | `GET /products` returns 200 with `total` above 0, and the first product has a name and a price. |
| `tests/test_cart.py` | Cart API tests using the `cart` fixture: add a product, and reject a missing quantity. |
| `tests/test_shop_data.py` | Data-quality rules run against `data/shop.db`, reusing the queries in `sql/data-quality.sql`. |

The API tests call https://api.practicesoftwaretesting.com, so they need an internet connection.

### How to run

Run everything:

```bash
pytest -v
```

Run one file:

```bash
pytest -v tests/test_cart.py
```

### Tests that fail on purpose

- `test_pytest_basics.py::test_get_weather_fails`: a deliberate wrong assertion, used to read a pytest failure.
- `test_cart.py::test_missing_quantity_is_rejected`: a product defect. The API returns 404 instead of 422 when `quantity` is missing.
- `test_shop_data.py`: four data defects in `shop.db`:
  - orders with no matching customer (3 rows)
  - shared customer emails (2 rows)
  - order items with a quantity below 1 (4 rows)
  - orders with no items (2 rows)

`test_no_product_has_negative_stock` passes, so that rule holds.
## Running the tests

- `pytest` runs the regression tests in `tests/`.
- `pytest experiments/` runs the experiments (chatbot rules, similarity metric and pass-at-k), which are not regression tests.

Some tests fail on purpose: `tests/test_agent.py` tests a mock support agent with real defects, and the experiment tests show where my rules and similarity metric disagree with my own labels.
