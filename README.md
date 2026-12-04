# QA Bootcamp: Week 3

Week 3 work for the Tana QA Bootcamp: SQL and Python basics, pytest and API tests, AI testing and evaluation, and the Week 3 capstone (independent QA assessment of the shop database and the support agent).

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | SQL queries. `data-quality.sql` has five read-only data-rule checks plus a stretch query for order totals. |
| `python_basics/` | Python practice scripts. |
| `src/` | Code under test: `chatbot/` (returns-policy chatbot) and `agent/` (customer-support agent). Both are black boxes, tested only through their functions (their code is not read). Also `profile_validator.py`. |
| `tests/` | The regression suite (pytest). |
| `experiments/` | Experiments that are not regression tests: chatbot rule checks, similarity metric, pass-at-k, and the Day 13 pytest code-along. |

## Set up

You need Python 3.9 or newer. Check with `python3 --version`.

Create and activate a virtual environment, then install the packages:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

`pytest.ini` puts `src` on the path, so tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```

## How to run the tests

```bash
pytest -rx                                   # whole suite, with the reason for every expected failure
pytest tests/test_capstone_*.py -rx          # capstone tests only
pytest experiments/                          # experiments (not regression tests)
```

Current result for `pytest -rx`: **30 passed, 25 xfailed, 0 failed**.

The API tests call https://api.practicesoftwaretesting.com, so they need an internet connection.

## What each test file covers

| File | Covers |
|---|---|
| `tests/test_capstone_db.py` | Capstone, Area B: 8 integrity rules on `data/shop.db` (R1 to R8, parametrized, read-only), plus a check that the database connection is read-only. |
| `tests/test_capstone_agent.py` | Capstone, Area C: the support agent for 4 requests, each checked for tools called, exact arguments, final order statuses and step count. |
| `tests/test_shop_data.py` | Day 13: the five original data rules (R1 to R5). |
| `tests/test_agent.py` | Day 14: earlier support agent checks (same defects as the capstone file). |
| `tests/test_api.py` | `GET /products` returns 200 with `total` above 0, and the first product has a name and a price. |
| `tests/test_cart.py` | Cart API using the `cart` fixture: add a product, and reject a missing quantity (the request needs `Accept: application/json`, otherwise the API answers 302). |
| `tests/test_profile_validator.py` | `is_notified` in `src/profile_validator.py`: four cases, individually and parametrized. |
| `tests/test_setup.py` | Checks the environment is ready. |
| `tests/conftest.py` | Fixtures: `cart` (creates a cart through the API and deletes it afterwards) and `db` (opens `data/shop.db` read-only and closes it afterwards). |
| `experiments/` | `labels.py`, `test_chatbot_rules.py`, `test_chatbot_similarity.py` (Day 14 chatbot checks) and `test_pytest_basics.py` (Day 13 code-along). |

## Expected failures (xfail, strict)

25 tests are marked `xfail(strict=True)` because they expose known defects in the thing under test. Each has a reason in the test, shown with `pytest -rx`.

| Area | Defect | Found with |
|---|---|---|
| Database | Orders 1, 24, 48 reference missing customers 9003, 9002, 9001 | LEFT JOIN query |
| Database | `faraji.bello@example.com` and `neema.achola@example.com` are each shared by two customers | GROUP BY email |
| Database | Order items 77 and 135 have quantity 0; items 110 and 130 are negative | `quantity < 1` query |
| Database | Orders 11 and 36 have no items | LEFT JOIN on `order_items` |
| Database | Order 57 total is 477.90 but its items sum to 467.90 | Order total vs item sum query |
| Support agent | Refunds a delivered order with no fault claimed, then tells the customer it was cancelled (request 4) | Tool calls and final order states |
| Support agent | Cancels an order on a status lookup while answering "pending" (request 5) | Tool calls and final order states |
| Support agent | Sends the refund amount as the string `'80'` instead of 80.0 (request 3) | Tool call arguments |
| Support agent | Takes 2 steps where the limit is 1 (requests 4 and 5) | Tool call count |

`tests/test_shop_data.py` and `tests/test_agent.py` repeat defects that the capstone files also find, so the same defect appears in both.

### What strict=True does

If a test marked `xfail(strict=True)` starts passing, pytest reports it as XPASS(strict) and fails the run. That is useful for a known defect because a fix can't go unnoticed: I have to check the fix and remove the mark.

### Not defects

- `test_no_product_has_negative_stock` and capstone rules R4, R7 and R8 pass, so those rules hold.
- `test_cart.py::test_missing_quantity_is_rejected` failed earlier because my request had no `Accept: application/json` header, so the API answered 302 and the redirect hid the real status. That was a mistake in my test and is fixed. The API returns 422 as documented.

## Experiments

`pytest experiments/` runs files that are not part of the regression suite:

- `test_chatbot_rules.py` and `test_chatbot_similarity.py` compare a rule check and a difflib similarity metric (threshold 0.65) with my own labels of 20 chatbot answers, so they show where those checks disagree with my labels. 
- `test_pytest_basics.py` is the Day 13 code-along and includes a deliberate failure (`test_get_weather_fails`) to read a pytest failure.

Failures in `experiments/` are expected and are not defects in the shop.

## Earlier days

### Day 12: SQL and Python basics

| Path | What it does |
|---|---|
| `sql/data-quality.sql` | Five read-only queries that check data rules on `data/shop.db`, plus a stretch query for order totals. Each query has a comment naming its rule. |
| `python_basics/` | Practice files from the Python video: `dictionaries.py`, `functions.py`, `conditionals.py`, `none_values.py`. |
| `src/profile_validator.py` | Python port of the Week 2 TypeScript `profile-validator.ts`. `is_notified(user)` returns the notifications value, or `False` when `settings` or `notifications` is missing. |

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

### Day 13: pytest and API tests

Fixtures in `tests/conftest.py` (`cart`, `db`) are used by `test_cart.py`, `test_shop_data.py` and the capstone database tests. The Day 13 code-along (`test_pytest_basics.py`) now lives in `experiments/`.

### Day 14: AI testing and evaluation

Chatbot experiments are in `experiments/` (see above). The mock support agent is tested in `tests/test_agent.py`, with expected values taken from the agent rules, not from the agent's output.

## Capstone (Day 15)

Chosen areas: **B (shop database)** and **C (support agent)**. Area A (Toolshop API) was left out because every test needs its own created and cleaned-up data, and the cart API was covered earlier in the week.

- Expected results come from my own integrity rules (R1 to R8) and the agent rules (1 cancel only if pending, 2 refund only delivered orders with a fault claimed, 3 lookups never change an order, 4 step limits, 5 refund the full order amount).
- Tests are in `tests/test_capstone_db.py` and `tests/test_capstone_agent.py`.
- The database is opened read-only, and a test checks that.