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