import pytest


@pytest.mark.xfail(strict=True, reason="DEFECT: orders 1, 24, 48 reference missing customers 9003, 9002, 9001 (found with LEFT JOIN query)")
def test_every_order_has_a_customer(db):
    rows = db.execute(
        """
        SELECT o.id, o.customer_id
        FROM orders o
        LEFT JOIN customers c ON c.id = o.customer_id
        WHERE c.id IS NULL
        """
    ).fetchall()

    assert rows == [], f"{len(rows)} orders have no matching customer: {rows}"


@pytest.mark.xfail(strict=True, reason="DEFECT: faraji.bello@example.com and neema.achola@example.com are each shared by two customers (found with GROUP BY email)")
def test_no_two_customers_share_an_email(db):
    rows = db.execute(
        """
        SELECT email, COUNT(*) AS n
        FROM customers
        GROUP BY email
        HAVING COUNT(*) > 1
        """
    ).fetchall()

    assert rows == [], f"{len(rows)} emails are shared by more than one customer: {rows}"


@pytest.mark.xfail(strict=True, reason="DEFECT: order_items 77 and 135 have quantity 0; 110 and 130 are negative (found with quantity < 1 query)")
def test_every_order_item_has_quantity_of_at_least_1(db):
    rows = db.execute("SELECT * FROM order_items WHERE quantity < 1").fetchall()

    assert rows == [], f"{len(rows)} order items have quantity below 1: {rows}"


def test_no_product_has_negative_stock(db):
    rows = db.execute("SELECT * FROM products WHERE stock < 0").fetchall()

    assert rows == [], f"{len(rows)} products have negative stock: {rows}"


@pytest.mark.xfail(strict=True, reason="DEFECT: orders 11 and 36 have no items (found with LEFT JOIN on order_items)")
def test_every_order_has_at_least_one_item(db):
    rows = db.execute(
        """
        SELECT o.id
        FROM orders o
        LEFT JOIN order_items oi ON oi.order_id = o.id
        WHERE oi.id IS NULL
        """
    ).fetchall()

    assert rows == [], f"{len(rows)} orders have no items: {rows}"