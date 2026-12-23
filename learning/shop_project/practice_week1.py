"""
LEARNING SHOP - WEEK 1 PRACTICE  (14-20 Dec 2026)
=================================================

STORY
-----
A small online shop has hired you. Products already work - you built a
ProductCRUD class in eCommerceDBconnection/. Now the owner wants the rest:
the stock room, the customer register, orders, cancellations and a sales
report. You build it in the Learning Shop database (learning_shop), so
your earlier project and its sampleEcomDB are never touched.

Ten problems, easy to hard. Each one is a function that receives an open
MySQL connection called conn - the same idea as your ProductCRUD, which
receives its connection instead of opening one itself.

HOW TO USE
----------
1. One-time setup (see learning/shop_project/README.md):
       pip install mysql-connector-python
       $env:DB_PASSWORD = "your_password"     # in the same PowerShell window
2. Copy this file into your own folder (keep this one clean):
       mkdir learning/shop_project/my_solutions
       copy learning/shop_project/practice_week1.py learning/shop_project/my_solutions/
3. Open YOUR copy. In each function, delete  raise NotImplementedError
   and write your code.
4. Run your copy:
       python learning/shop_project/my_solutions/practice_week1.py
5. Read the result for each problem:
       [TODO]  - not written yet
       [PASS]  - correct
       [FAIL]  - runs, but the answer is wrong (the message says why)
       [ERROR] - your code crashed (the message says which error)
6. Keep going until "Score: 10/10". Then ask Claude: /review-practice

THE SELF-CHECK USES ITS OWN DATABASE
------------------------------------
Before EVERY problem, the self-check rebuilds a separate test database,
learning_shop_test, from schema.sql. So every check starts from the same
sample data below, and your learning_shop data is never changed by it.

SAMPLE DATA (what every check starts with)
------------------------------------------
products   id  name                      category     price    stock
           1   Wireless Mouse            Electronics   599.00    50
           2   Mechanical Keyboard       Electronics  2499.50    20
           3   Cotton T-Shirt            Clothing      399.00   100
           4   Steel Water Bottle        Kitchen       249.99    75
           5   Python Programming Book   Books         899.00    15
           6   Masala Chai Powder 250g   Grocery       180.00     0
customers  1 Priya Raman (Chennai)   2 Arun Kumar (Bengaluru)
           3 Meena Iyer (Coimbatore, no phone, no orders)
orders     id  customer  status     ordered_at   lines (product x quantity @ price)
           1   Priya     delivered  2026-11-02   Mouse x1 @599.00, Bottle x2 @249.99
           2   Priya     shipped    2026-12-01   Book x1 @899.00
           3   Arun      placed     2026-12-10   Keyboard x1 @2499.50, T-Shirt x3 @399.00
           4   Arun      cancelled  2026-12-11   Chai Powder x1 @180.00

TOOLS YOU WILL NEED
-------------------
    cursor = conn.cursor()                    # rows as tuples
    cursor = conn.cursor(dictionary=True)     # rows as dicts: row["full_name"]
    cursor.execute("SELECT ... WHERE id = %s", (5,))   # ALWAYS %s, never f-strings
    cursor.fetchone()  /  cursor.fetchall()
    cursor.rowcount        # how many rows an UPDATE / DELETE changed
    cursor.lastrowid       # the new id after an INSERT
    conn.commit()          # save changes - without it they are lost
    conn.rollback()        # undo everything since the last commit
    try:
        ...
    except mysql.connector.Error as error:
        error.errno        # compare with errorcode.ER_DUP_ENTRY (1062),
                           # errorcode.ER_ROW_IS_REFERENCED_2 (1451) ...
Money columns come back as Decimal("599.00"). Keep them as Decimal.

BONUS (no code) - bridge to HTTP
--------------------------------
In learning/shop_project/my_solutions/crud_to_http.md, write a table: for
each function below, which HTTP method and URL it would be in a web API,
the success status code, and one error status code. Example row:
    find_customer_by_email | GET /customers?email=arun@example.com | 200 | 404
learning/06_http/how_to_test_http_methods_locally.md shows how methods work.
"""

import sys
from decimal import Decimal
from pathlib import Path

try:
    import mysql.connector
    from mysql.connector import errorcode
except ImportError:
    sys.exit("Install the MySQL connector first:  pip install mysql-connector-python")

# Lets this file find db.py and schema.sql from shop_project/ AND from my_solutions/.
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from db import login_settings  # noqa: E402


# ---------------------------------------------------------------
# Problem 1: Reorder list  (SELECT, WHERE, ORDER BY)      Level: Easy
# ---------------------------------------------------------------
def low_stock(conn, limit):
    """
    REAL LIFE: Every evening the shopkeeper writes a reorder list: every
    product with LESS than `limit` pieces left.
    Return a list of (product_name, stock) tuples, lowest stock first
    (same stock -> alphabetical by name).

    Example: low_stock(conn, 20) -> [("Masala Chai Powder 250g", 0),
                                     ("Python Programming Book", 15)]
             (the keyboard has exactly 20, so it is NOT on the list)
    """
    sql="""
    SELECT product_name,stock
    from products
    where stock<%s,20
    order by stock asc,product_name asc;
    """
cursor= conn.cursor()
cursor.execute(sql, (limit,))
result=cursor.fetchall()
cursor.close()
#return result

# ---------------------------------------------------------------
# Problem 2: New stock arrived  (UPDATE + commit)         Level: Easy
# ---------------------------------------------------------------
def restock(conn, product_id, quantity):
    """
    REAL LIFE: A delivery van brings new stock. Add `quantity` to the
    product's stock, save it, and return the NEW stock.
    - quantity must be a whole number above 0, else raise ValueError
    - no such product -> raise LookupError

    Example: restock(conn, 6, 40) -> 40      restock(conn, 6, 0) -> ValueError
    """
    def restock(conn, product_id, quantity):
        if not isinstance(quantity, int):
            raise ValueError("Quantity must be a whole number above 0")
    sql="""
    update products
    set stock = stock + %s
    where id= %s
    """
    cursor=conn.cursor() 
    cursor.excute(sql,(quantity,product_id))
    if cursor.rowcount ==0:
        cursor.close()
        raise LookupError("product not found")
    cursor.execute(
        "select from products where id= %s," 
         (product_id,)
    )
    result=cursor.fetchone()
    cursor.close()
    return result[0]
print(restock(conn,6,40))


# ---------------------------------------------------------------
# Problem 3: Who is this?  (dictionary cursor)            Level: Easy
# ---------------------------------------------------------------
def find_customer_by_email(conn, email):
    """
    REAL LIFE: A customer calls and gives their email. Return their row as a
    dict with the keys customer_id, full_name, email, phone, city - or None
    if no customer has that email.

    Example: find_customer_by_email(conn, "arun@example.com")["city"] -> "Bengaluru"
             find_customer_by_email(conn, "nobody@example.com") -> None
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 4: New customer sign-up  (INSERT, errno)        Level: Medium
# ---------------------------------------------------------------
def add_customer(conn, full_name, email, phone=None, city=None):
    """
    REAL LIFE: The sign-up form. Save the customer and return the new
    customer_id. Raise ValueError when:
    - full_name is empty or only spaces
    - email has no "@" in it
    - the email is already registered (MySQL refuses the duplicate with
      error number 1062 - catch it and raise ValueError instead)

    Example: add_customer(conn, "Karthik S", "karthik@example.com", city="Madurai") -> 4
             add_customer(conn, "Priya R", "priya@example.com") -> ValueError
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 5: Edit profile  (UPDATE with a whitelist)      Level: Medium
# ---------------------------------------------------------------
def update_customer(conn, customer_id, **changes):
    """
    REAL LIFE: The "Edit profile" page. Only full_name, phone and city may
    change (email is the login - not allowed here).
    Return True if the customer exists (and is now updated), False if there
    is no such customer.
    - any other key, or no changes at all -> raise ValueError
    - column names can't be %s parameters, so only put names from your
      allowed list into the SQL (like UPDATABLE_COLUMNS in your ProductCRUD)

    TRAP: cursor.rowcount counts rows that really CHANGED. Setting Priya's
    city to "Chennai" when it is already "Chennai" gives 0 - but Priya
    exists, so the answer must still be True.

    Example: update_customer(conn, 3, city="Chennai", phone="9000000001") -> True
             update_customer(conn, 99, city="Pune") -> False
             update_customer(conn, 2, email="x@y.com") -> ValueError
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 6: Close an account  (DELETE, foreign keys)     Level: Medium
# ---------------------------------------------------------------
def delete_customer(conn, customer_id):
    """
    REAL LIFE: A customer asks to close their account. Old bills must stay,
    so a customer WITH orders can never be deleted.
    Return True if deleted, False if there is no such customer.
    If the customer has orders, raise ValueError (MySQL refuses with error
    number 1451 because orders.customer_id points to them).

    Example: delete_customer(conn, 3) -> True     (Meena has no orders)
             delete_customer(conn, 1) -> ValueError
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 7: Print the bill  (JOIN 4 tables)              Level: Medium
# ---------------------------------------------------------------
def order_details(conn, order_id):
    """
    REAL LIFE: The bill printed for an order. Return a dict:
        {"order_id": 3, "customer": "Arun Kumar", "status": "placed",
         "items": [("Mechanical Keyboard", 1, Decimal("2499.50"), Decimal("2499.50")),
                   ("Cotton T-Shirt", 3, Decimal("399.00"), Decimal("1197.00"))],
         "total": Decimal("3696.50")}
    items = (product_name, quantity, unit_price, line_total), in product_id order.
    Use unit_price from order_items - NOT today's price from products.
    No such order -> return None.
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 8: Checkout  (transaction: all or nothing)      Level: Hard
# ---------------------------------------------------------------
def place_order(conn, customer_id, items):
    """
    REAL LIFE: The "Place order" button. items is a list of
    (product_id, quantity) pairs, for example [(1, 2), (5, 1)].
    In ONE transaction:
      1. insert the order (status 'placed') for this customer
      2. insert one order_items row per item, with unit_price = the
         product's CURRENT price
      3. reduce each product's stock by its quantity
    Return the new order_id.

    Raise ValueError - and save NOTHING (rollback) - when:
      - items is empty, or a quantity is not a whole number above 0
      - the same product appears twice in items
      - the customer or any product does not exist
      - any product has less stock than asked for

    Example: place_order(conn, 3, [(1, 2), (5, 1)]) -> 5
                 (bill total 2097.00; Mouse stock 50 -> 48, Book 15 -> 14)
             place_order(conn, 1, [(1, 1), (6, 1)]) -> ValueError
                 (Chai Powder has 0 left, so the Mouse is NOT sold either)
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 9: Cancel order  (transaction + rules)          Level: Hard
# ---------------------------------------------------------------
def cancel_order(conn, order_id):
    """
    REAL LIFE: Only orders that are 'placed' or 'shipped' can be cancelled.
    In ONE transaction: set the status to 'cancelled' and put every line's
    quantity back into stock. Return True.
    - 'delivered' or already 'cancelled' -> raise ValueError (nothing changes)
    - no such order -> raise LookupError

    Example: cancel_order(conn, 3) -> True
                 (Keyboard stock 20 -> 21, T-Shirt 100 -> 103)
             cancel_order(conn, 1) -> ValueError   (already delivered)
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 10: Owner's report  (GROUP BY, LEFT JOIN)       Level: Hard
# ---------------------------------------------------------------
def sales_report(conn):
    """
    REAL LIFE: The owner's monthly meeting. Cancelled orders never count.
    Return a dict:
        {"monthly": {"2026-11": Decimal("1098.98"), "2026-12": Decimal("4595.50")},
         "top_customer": ("Arun Kumar", Decimal("3696.50")),
         "never_ordered": ["Meena Iyer"]}
    - monthly: sales per month, month written as "YYYY-MM"
      (hint: DATE_FORMAT(ordered_at, '%Y-%m'))
    - top_customer: who spent the most, and how much
    - never_ordered: names of customers with no orders at all, A-Z
      (hint: LEFT JOIN ... WHERE orders.order_id IS NULL)
    """
    raise NotImplementedError  # delete this line and write your code


# =====================================================================
# SELF-CHECK - run this file to test your answers. Do not edit below.
# =====================================================================
TEST_DB = "learning_shop_test"   # rebuilt before every check; never learning_shop


def _schema_statements():
    """schema.sql, pointed at learning_shop_test, split into statements."""
    for folder in (HERE, HERE.parent):
        if (folder / "schema.sql").exists():
            text = (folder / "schema.sql").read_text(encoding="utf-8")
            break
    else:
        raise FileNotFoundError("schema.sql not found next to this file or one folder up")
    lines = [line.split("--")[0] for line in text.splitlines()]
    sql = "\n".join(lines).replace("learning_shop", TEST_DB)
    return [statement.strip() for statement in sql.split(";") if statement.strip()]


def _fresh_test_db():
    conn = mysql.connector.connect(**login_settings(), autocommit=True)
    try:
        cursor = conn.cursor()
        cursor.execute(f"DROP DATABASE IF EXISTS {TEST_DB}")
        for statement in _schema_statements():
            cursor.execute(statement)
            if cursor.with_rows:
                cursor.fetchall()
        cursor.close()
    finally:
        conn.close()


def _peek(sql, params=()):
    """Read COMMITTED data through a separate connection."""
    conn = mysql.connector.connect(**login_settings(), database=TEST_DB, autocommit=True)
    try:
        cursor = conn.cursor()
        cursor.execute(sql, params)
        rows = cursor.fetchall()
        cursor.close()
        return rows
    finally:
        conn.close()


def _stock(product_id):
    return _peek("SELECT stock FROM products WHERE product_id = %s", (product_id,))[0][0]


def _count(table):
    return _peek(f"SELECT COUNT(*) FROM {table}")[0][0]


def _money(value):
    return Decimal(str(value)).quantize(Decimal("0.01"))


def _raises(error_type, func, *args, **kwargs):
    try:
        func(*args, **kwargs)
    except error_type:
        return True
    except NotImplementedError:
        raise
    except Exception:
        return False
    return False


NOT_SAVED = " (not saved - did you call conn.commit()?)"


def _check_low_stock(conn):
    want = [("Masala Chai Powder 250g", 0), ("Python Programming Book", 15)]
    got = low_stock(conn, 20)
    got_list = [tuple(row) for row in got] if got is not None else None
    assert got_list == want, f"low_stock(conn, 20) should be {want}, got {got!r}"
    got = low_stock(conn, 0)
    assert list(got) == [], f"low_stock(conn, 0) should be [], got {got!r}"


def _check_restock(conn):
    got = restock(conn, 6, 40)
    assert got == 40, f"restock(conn, 6, 40) should return 40, got {got!r}"
    assert _stock(6) == 40, "after restock(conn, 6, 40) the database still shows stock " \
                            f"{_stock(6)}" + NOT_SAVED
    for args in [(6, 0), (6, -5), (6, 2.5)]:
        assert _raises(ValueError, restock, conn, *args), f"restock(conn, {args[0]}, {args[1]}) should raise ValueError"
    assert _raises(LookupError, restock, conn, 99, 5), "restock(conn, 99, 5) should raise LookupError"
    assert _stock(6) == 40, f"wrong calls changed the stock to {_stock(6)} - they must change nothing"


def _check_find_customer(conn):
    got = find_customer_by_email(conn, "arun@example.com")
    assert isinstance(got, dict), f"find_customer_by_email(conn, 'arun@example.com') should return a dict, got {got!r}"
    for key, want in [("customer_id", 2), ("full_name", "Arun Kumar"), ("phone", "9123456780"), ("city", "Bengaluru")]:
        assert got.get(key) == want, f"Arun's {key} should be {want!r}, got {got.get(key)!r}"
    meena = find_customer_by_email(conn, "meena@example.com")
    assert meena and meena.get("phone") is None, f"Meena has no phone, so phone should be None, got {meena!r}"
    got = find_customer_by_email(conn, "nobody@example.com")
    assert got is None, f"find_customer_by_email(conn, 'nobody@example.com') should be None, got {got!r}"


def _check_add_customer(conn):
    got = add_customer(conn, "Karthik S", "karthik@example.com", city="Madurai")
    assert got == 4, f"the first new customer should get customer_id 4, got {got!r}"
    rows = _peek("SELECT full_name, phone, city FROM customers WHERE email = 'karthik@example.com'")
    assert rows == [("Karthik S", None, "Madurai")], f"Karthik in the database: {rows}" + \
        (NOT_SAVED if not rows else "")
    cases = [("Priya R", "priya@example.com"), ("Ravi", "ravi.example.com"), ("   ", "blank@example.com")]
    for name, email in cases:
        assert _raises(ValueError, add_customer, conn, name, email), \
            f"add_customer(conn, {name!r}, {email!r}) should raise ValueError"
    assert _count("customers") == 4, f"bad sign-ups must not be saved: {_count('customers')} customers, want 4"


def _check_update_customer(conn):
    got = update_customer(conn, 3, city="Chennai", phone="9000000001")
    assert got is True, f"update_customer(conn, 3, city='Chennai', phone='9000000001') should be True, got {got!r}"
    rows = _peek("SELECT city, phone FROM customers WHERE customer_id = 3")
    assert rows == [("Chennai", "9000000001")], f"Meena in the database: {rows}" + NOT_SAVED
    got = update_customer(conn, 1, city="Chennai")
    assert got is True, f"update_customer(conn, 1, city='Chennai') - Priya exists (city unchanged) - should be True, got {got!r}"
    got = update_customer(conn, 99, city="Pune")
    assert got is False, f"update_customer(conn, 99, city='Pune') should be False, got {got!r}"
    assert _raises(ValueError, update_customer, conn, 2, email="x@y.com"), \
        "update_customer(conn, 2, email='x@y.com') should raise ValueError"
    assert _raises(ValueError, update_customer, conn, 2), "update_customer(conn, 2) with no changes should raise ValueError"


def _check_delete_customer(conn):
    got = delete_customer(conn, 3)
    assert got is True, f"delete_customer(conn, 3) should be True, got {got!r}"
    assert _count("customers") == 2, f"Meena is still in the database{NOT_SAVED}"
    got = delete_customer(conn, 3)
    assert got is False, f"deleting Meena a second time should be False, got {got!r}"
    assert _raises(ValueError, delete_customer, conn, 1), "delete_customer(conn, 1) - Priya has orders - should raise ValueError"
    assert _count("customers") == 2, "Priya must not be deleted"


def _check_order_details(conn):
    got = order_details(conn, 3)
    assert isinstance(got, dict), f"order_details(conn, 3) should return a dict, got {got!r}"
    for key, want in [("order_id", 3), ("customer", "Arun Kumar"), ("status", "placed")]:
        assert got.get(key) == want, f"order_details(conn, 3)[{key!r}] should be {want!r}, got {got.get(key)!r}"
    want_items = [("Mechanical Keyboard", 1, _money("2499.50"), _money("2499.50")),
                  ("Cotton T-Shirt", 3, _money("399.00"), _money("1197.00"))]
    got_items = [(name, qty, _money(price), _money(line)) for name, qty, price, line in got.get("items", [])]
    assert got_items == want_items, f"order 3 items should be {want_items}, got {got.get('items')!r}"
    assert _money(got.get("total")) == _money("3696.50"), f"order 3 total should be 3696.50, got {got.get('total')!r}"
    total = order_details(conn, 1).get("total")
    assert _money(total) == _money("1098.98"), f"order 1 total should be 1098.98, got {total!r}"
    got = order_details(conn, 99)
    assert got is None, f"order_details(conn, 99) should be None, got {got!r}"


def _check_place_order(conn):
    new_id = place_order(conn, 3, [(1, 2), (5, 1)])
    assert new_id == 5, f"place_order(conn, 3, [(1, 2), (5, 1)]) should return order_id 5, got {new_id!r}"
    lines = _peek("SELECT product_id, quantity, unit_price FROM order_items WHERE order_id = 5 ORDER BY product_id")
    want = [(1, 2, _money("599.00")), (5, 1, _money("899.00"))]
    assert [(p, q, _money(u)) for p, q, u in lines] == want, f"order 5 lines in the database: {lines}" + \
        (NOT_SAVED if not lines else "")
    assert (_stock(1), _stock(5)) == (48, 14), f"stock of Mouse/Book should be 48/14, got {_stock(1)}/{_stock(5)}"
    bad_calls = [(1, [(1, 1), (6, 1)]), (1, []), (99, [(1, 1)]), (1, [(1, 1), (1, 2)]), (1, [(42, 1)]), (1, [(1, 0)])]
    for customer_id, items in bad_calls:
        assert _raises(ValueError, place_order, conn, customer_id, items), \
            f"place_order(conn, {customer_id}, {items}) should raise ValueError"
        assert _count("orders") == 5 and _stock(1) == 48, \
            f"place_order(conn, {customer_id}, {items}) failed but left changes behind " \
            f"({_count('orders')} orders, Mouse stock {_stock(1)}) - use conn.rollback()"
    assert _count("order_items") == 8, f"failed orders left order_items rows behind ({_count('order_items')}, want 8)"
    # A good order after the failed ones commits. Without rollback, half-done work
    # from a failed order would be saved together with it.
    place_order(conn, 2, [(4, 1)])
    assert (_count("orders"), _count("order_items"), _stock(1), _stock(4)) == (6, 9, 48, 74), \
        "a good order after the failed ones also saved leftovers of a failed order " \
        f"({_count('orders')} orders, want 6; Mouse stock {_stock(1)}, want 48) - " \
        "call conn.rollback() when an order fails"


def _check_cancel_order(conn):
    got = cancel_order(conn, 3)
    assert got is True, f"cancel_order(conn, 3) should be True, got {got!r}"
    status = _peek("SELECT status FROM orders WHERE order_id = 3")[0][0]
    assert status == "cancelled", f"order 3 status in the database is {status!r}" + NOT_SAVED
    assert (_stock(2), _stock(3)) == (21, 103), f"Keyboard/T-Shirt stock should be 21/103, got {_stock(2)}/{_stock(3)}"
    assert cancel_order(conn, 2) is True and _stock(5) == 16, "cancelling shipped order 2 should give the Book back (stock 16)"
    for order_id in (1, 3, 4):
        assert _raises(ValueError, cancel_order, conn, order_id), f"cancel_order(conn, {order_id}) should raise ValueError"
    assert _raises(LookupError, cancel_order, conn, 99), "cancel_order(conn, 99) should raise LookupError"
    assert (_stock(2), _stock(3), _stock(6)) == (21, 103, 0), "refused cancels must not change any stock"


def _check_sales_report(conn):
    got = sales_report(conn)
    assert isinstance(got, dict), f"sales_report(conn) should return a dict, got {got!r}"
    monthly = {month: _money(value) for month, value in (got.get("monthly") or {}).items()}
    want = {"2026-11": _money("1098.98"), "2026-12": _money("4595.50")}
    assert monthly == want, f"monthly should be {want}, got {got.get('monthly')!r}"
    name, spent = got.get("top_customer") or (None, 0)
    assert (name, _money(spent)) == ("Arun Kumar", _money("3696.50")), \
        f"top_customer should be ('Arun Kumar', 3696.50), got {got.get('top_customer')!r}"
    assert list(got.get("never_ordered") or []) == ["Meena Iyer"], \
        f"never_ordered should be ['Meena Iyer'], got {got.get('never_ordered')!r}"


CHECKS = [
    ("1. Reorder list", _check_low_stock),
    ("2. New stock arrived", _check_restock),
    ("3. Who is this?", _check_find_customer),
    ("4. New customer sign-up", _check_add_customer),
    ("5. Edit profile", _check_update_customer),
    ("6. Close an account", _check_delete_customer),
    ("7. Print the bill", _check_order_details),
    ("8. Checkout", _check_place_order),
    ("9. Cancel order", _check_cancel_order),
    ("10. Owner's report", _check_sales_report),
]


def run_self_check():
    try:
        _fresh_test_db()
    except mysql.connector.Error as error:
        print("Could not prepare the test database:", error)
        print('Check: is MySQL running? Did you set $env:DB_PASSWORD = "your_password" in this window?')
        return
    passed = 0
    for title, check in CHECKS:
        _fresh_test_db()                       # same sample data for every problem
        conn = mysql.connector.connect(**login_settings(), database=TEST_DB)
        try:
            check(conn)
        except NotImplementedError:
            print(f"[TODO]  {title}")
        except AssertionError as error:
            print(f"[FAIL]  {title} -> {error}")
        except Exception as error:
            print(f"[ERROR] {title} -> {type(error).__name__}: {error}")
        else:
            print(f"[PASS]  {title}")
            passed += 1
        finally:
            conn.close()
    print(f"\nScore: {passed}/{len(CHECKS)}")


if __name__ == "__main__":
    run_self_check()
