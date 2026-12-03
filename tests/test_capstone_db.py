import sqlite3

import pytest

# Each rule: id, plain-English rule (my own), SQL returning VIOLATING rows.
# Expected result for every rule is "no violating rows".
RULES = [
    ("R1_order_has_customer",
     "Every order belongs to a customer that exists",
     """SELECT o.id, o.customer_id FROM orders o
        LEFT JOIN customers c ON c.id = o.customer_id WHERE c.id IS NULL"""),
    ("R2_unique_email",
     "No two customers share an email",
     "SELECT email, COUNT(*) FROM customers GROUP BY email HAVING COUNT(*) > 1"),
    ("R3_item_quantity_positive",
     "Every order item has quantity >= 1",
     "SELECT id, order_id, quantity FROM order_items WHERE quantity < 1"),
    ("R4_stock_not_negative",
     "No product has negative stock",
     "SELECT id, name, stock FROM products WHERE stock < 0"),
    ("R5_order_has_items",
     "Every order has at least one item",
     """SELECT o.id FROM orders o
        LEFT JOIN order_items oi ON oi.order_id = o.id WHERE oi.id IS NULL"""),
    ("R6_total_matches_items",
     "Order total equals the sum of quantity x unit_price of its items",
     """SELECT o.id, o.total, ROUND(SUM(oi.quantity * oi.unit_price), 2) AS items_total
        FROM orders o JOIN order_items oi ON oi.order_id = o.id
        GROUP BY o.id
        HAVING ABS(o.total - SUM(oi.quantity * oi.unit_price)) > 0.01"""),
    ("R7_item_has_product",
     "Every order item points to a product that exists",
     """SELECT oi.id, oi.product_id FROM order_items oi
        LEFT JOIN products p ON p.id = oi.product_id WHERE p.id IS NULL"""),
    ("R8_item_has_order",
     "Every order item points to an order that exists",
     """SELECT oi.id, oi.order_id FROM order_items oi
        LEFT JOIN orders o ON o.id = oi.order_id WHERE o.id IS NULL"""),
]

# Known defects: strict xfail, so the suite goes red if a defect is silently fixed.
KNOWN = {
    "R1_order_has_customer": "DEFECT: orders 1, 24, 48 reference missing customers 9003, 9002, 9001",
    "R2_unique_email": "DEFECT: faraji.bello@example.com and neema.achola@example.com are each shared by two customers",
    "R3_item_quantity_positive": "DEFECT: order_items 77 and 135 have quantity 0; 110 and 130 are negative",
    "R5_order_has_items": "DEFECT: orders 11 and 36 have no items",
    "R6_total_matches_items": "DEFECT: order 57 total is 477.90 but its items sum to 467.90",
}


def _params():
    for rule_id, desc, sql in RULES:
        marks = []
        if rule_id in KNOWN:
            marks.append(pytest.mark.xfail(strict=True, reason=KNOWN[rule_id]))
        yield pytest.param(desc, sql, id=rule_id, marks=marks)


@pytest.mark.parametrize("desc, sql", _params())
def test_data_integrity_rule(db, desc, sql):
    rows = db.execute(sql).fetchall()
    assert rows == [], f"Rule broken: {desc}. {len(rows)} row(s): {rows}"


def test_db_connection_is_read_only(db):
    # Risk: the fixture opens the DB read-write, so a test could silently change the data.
    # Source: brief says "You may only read the database. Do not modify its contents."
    with pytest.raises(sqlite3.OperationalError):
        db.execute(
            "INSERT INTO customers (name, email, country, created_at) "
            "VALUES ('x', 'x@example.com', 'KE', '2026-12-04')"
        )