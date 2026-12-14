"""
HTTP - PRACTICE PROBLEMS
========================

Ten real-life problems, easy to hard. In each one YOU are the programmer
writing the chai shop's mobile app: every function talks to the chai shop
server (shop_server.py) using the requests library.

Do these after lesson 06. Problem 10 needs lesson 4 (redirects).

HOW TO USE
----------
1. Copy this file into your own folder (do not solve it here, keep this one clean):
       mkdir learning/06_http/my_solutions
       copy learning/06_http/practice_problems.py learning/06_http/my_solutions/
2. Open YOUR copy. In each function, delete the line
       raise NotImplementedError
   and write your code. Use BASE_URL, for example  BASE_URL + "/menu".
3. Run your copy (the chai shop opens automatically):
       python learning/06_http/my_solutions/practice_problems.py
4. Read the result for each problem:
       [TODO]  - you have not written it yet
       [PASS]  - correct
       [FAIL]  - it runs, but the answer is wrong (the message says why)
       [ERROR] - your code crashed (the message says which error)
5. Keep going until you see "Score: 10/10". Then ask Claude: /review-practice
"""

import sys
from pathlib import Path

import requests

# Lets this file find shop_server.py from learning/06_http/ AND from my_solutions/.
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from shop_server import STAFF_TOKEN, start_in_background  # noqa: E402

BASE_URL = start_in_background()      # "http://127.0.0.1:8765"


# ---------------------------------------------------------------
# Problem 1: Menu board  (GET + json)                     Level: Easy
# ---------------------------------------------------------------
def menu_names():
    """
    REAL LIFE: The shop's TV screen shows only the names of the items.
    Fetch GET /menu and return a list of the item names, in the same
    order the server sends them.

    Example: menu_names() -> ["Masala Chai", "Filter Coffee", "Samosa",
                              "Bun Butter Jam", "Ginger Tea"]
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 2: Price check  (status codes)                  Level: Easy
# ---------------------------------------------------------------
def price_of(item_id):
    """
    REAL LIFE: A customer scans an item code at the counter. Return its
    price in rupees using GET /menu/<item_id>. If the item does not
    exist (the server answers 404), return None instead of crashing.

    Example: price_of(3) -> 15        price_of(99) -> None
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 3: Budget pick  (query parameters)              Level: Easy
# ---------------------------------------------------------------
def cheapest_in(category):
    """
    REAL LIFE: "What is the cheapest tea you have?" Ask the server for
    only that category using params= (GET /menu?category=...) and return
    the NAME of the cheapest item. If the category has no items, return None.

    Example: cheapest_in("tea") -> "Masala Chai"
             cheapest_in("snack") -> "Samosa"
             cheapest_in("juice") -> None
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 4: Health check  (status code families)         Level: Medium
# ---------------------------------------------------------------
def status_family(path):
    """
    REAL LIFE: A monitoring bot checks the shop's pages every minute.
    GET the path WITHOUT following redirects, and return the family of
    the status code as a string: "2xx", "3xx", "4xx" or "5xx".

    Example: status_family("/menu") -> "2xx"
             status_family("/old-menu") -> "3xx"
             status_family("/menu/99") -> "4xx"
             status_family("/broken") -> "5xx"
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 5: Order by name  (GET then POST)               Level: Medium
# ---------------------------------------------------------------
def place_order(customer, item_name, quantity):
    """
    REAL LIFE: Customers say "2 Samosa", not "item 3". Find the item's id
    from GET /menu by its name, then POST /orders with JSON
    {"customer": ..., "item_id": ..., "quantity": ...}.
    Return the order dict the server sends back.
    If the name is not on the menu, raise ValueError("Pizza is not on the menu").

    Example: place_order("Priya", "Samosa", 3)["total"] -> 45
             place_order("Priya", "Pizza", 1) -> raises ValueError
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 6: "Make it 3 cups"  (PATCH)                    Level: Medium
# ---------------------------------------------------------------
def change_quantity(order_id, quantity):
    """
    REAL LIFE: The customer changes their mind. Update ONLY the quantity
    of the order with PATCH /orders/<order_id> and return the updated
    order dict. If there is no such order (404), return None.

    Example: change_quantity(1, 3)["quantity"] -> 3
             change_quantity(9999, 3) -> None
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 7: Cancel button  (DELETE)                      Level: Medium
# ---------------------------------------------------------------
def cancel_order(order_id):
    """
    REAL LIFE: The "Cancel order" button in the app. DELETE the order and
    return True if it was cancelled (204), or False if there was no such
    order (404).

    Example: cancel_order(1) -> True     then cancel_order(1) again -> False
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 8: Stay logged in  (cookies + Session)          Level: Medium
# ---------------------------------------------------------------
def login_and_whoami(name):
    """
    REAL LIFE: After login, the app shows "Hello, <name>" at the top.
    Use ONE requests.Session(): POST /login with JSON {"name": name},
    then GET /me, and return the name the server remembers.

    Example: login_and_whoami("Meena") -> "Meena"
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 9: Day's income  (Authorization header)         Level: Hard
# ---------------------------------------------------------------
def kitchen_income(token):
    """
    REAL LIFE: At closing time the owner checks the day's income. Call
    GET /kitchen with the header  Authorization: Bearer <token>  and
    return the sum of "total" of all orders.
    If the server answers 401 or 403, raise PermissionError with the
    server's error message.

    Example: kitchen_income(STAFF_TOKEN) -> 145   (depends on the orders placed)
             kitchen_income("guess") -> raises PermissionError
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 10: Follow the signboards  (redirects by hand)  Level: Hard
# ---------------------------------------------------------------
def final_path(path, max_hops=5):
    """
    REAL LIFE: The shop moved, and a board at the old place says "we are
    now at ...". Follow redirects YOURSELF: GET with allow_redirects=False;
    while the status is 3xx, read the Location header and go there.
    Return the path where you finally got a non-3xx answer.
    If you need more than max_hops redirects, raise RuntimeError
    (someone made a loop of signboards).

    Example: final_path("/old-menu") -> "/menu"
             final_path("/menu") -> "/menu"
    """
    raise NotImplementedError  # delete this line and write your code


# =====================================================================
# SELF-CHECK - run this file to test your answers. Do not edit below.
# =====================================================================
def _new_order(customer="Checker", item_id=1, quantity=1):
    response = requests.post(BASE_URL + "/orders",
                             json={"customer": customer, "item_id": item_id, "quantity": quantity})
    return response.json()["id"]


def _check_menu_names():
    want = ["Masala Chai", "Filter Coffee", "Samosa", "Bun Butter Jam", "Ginger Tea"]
    got = menu_names()
    assert got == want, f"menu_names() should be {want}, got {got!r}"


def _check_price_of():
    for item_id, want in [(3, 15), (4, 30), (99, None)]:
        got = price_of(item_id)
        assert got == want, f"price_of({item_id}) should be {want!r}, got {got!r}"


def _check_cheapest_in():
    for category, want in [("tea", "Masala Chai"), ("snack", "Samosa"),
                           ("coffee", "Filter Coffee"), ("juice", None)]:
        got = cheapest_in(category)
        assert got == want, f"cheapest_in({category!r}) should be {want!r}, got {got!r}"


def _check_status_family():
    for path, want in [("/menu", "2xx"), ("/old-menu", "3xx"), ("/menu/99", "4xx"),
                       ("/kitchen", "4xx"), ("/broken", "5xx")]:
        got = status_family(path)
        assert got == want, f"status_family({path!r}) should be {want!r}, got {got!r}"


def _check_place_order():
    order = place_order("Priya", "Samosa", 3)
    assert isinstance(order, dict), f"place_order should return the order dict, got {order!r}"
    assert order.get("item_name") == "Samosa", f"ordered Samosa, server has {order.get('item_name')!r}"
    assert order.get("total") == 45, f"3 Samosa should cost 45, got {order.get('total')!r}"
    saved = requests.get(f"{BASE_URL}/orders/{order['id']}")
    assert saved.status_code == 200, "the order was not saved on the server"
    try:
        place_order("Priya", "Pizza", 1)
    except ValueError:
        pass
    else:
        raise AssertionError("place_order('Priya', 'Pizza', 1) should raise ValueError")


def _check_change_quantity():
    order_id = _new_order(quantity=1)
    order = change_quantity(order_id, 3)
    assert isinstance(order, dict) and order.get("quantity") == 3, \
        f"change_quantity({order_id}, 3) should return the order with quantity 3, got {order!r}"
    saved = requests.get(f"{BASE_URL}/orders/{order_id}").json()
    assert saved["customer"] == "Checker", "PATCH should keep the customer name - did you use PUT?"
    got = change_quantity(9999, 3)
    assert got is None, f"change_quantity(9999, 3) should be None, got {got!r}"


def _check_cancel_order():
    order_id = _new_order()
    first = cancel_order(order_id)
    assert first is True, f"first cancel_order({order_id}) should be True, got {first!r}"
    second = cancel_order(order_id)
    assert second is False, f"second cancel_order({order_id}) should be False, got {second!r}"


def _check_login_and_whoami():
    for name in ("Meena", "Arun"):
        got = login_and_whoami(name)
        assert got == name, f"login_and_whoami({name!r}) should be {name!r}, got {got!r}"


def _check_kitchen_income():
    _new_order("Karthik", 4, 2)
    all_orders = requests.get(BASE_URL + "/kitchen",
                              headers={"Authorization": f"Bearer {STAFF_TOKEN}"}).json()
    want = sum(order["total"] for order in all_orders)
    got = kitchen_income(STAFF_TOKEN)
    assert got == want, f"kitchen_income(STAFF_TOKEN) should be {want}, got {got!r}"
    try:
        kitchen_income("guess")
    except PermissionError:
        pass
    else:
        raise AssertionError("kitchen_income('guess') should raise PermissionError")


def _check_final_path():
    for path, want in [("/old-menu", "/menu"), ("/menu", "/menu"), ("/menu/99", "/menu/99")]:
        got = final_path(path)
        assert got == want, f"final_path({path!r}) should be {want!r}, got {got!r}"


CHECKS = [
    ("1. Menu board", _check_menu_names),
    ("2. Price check", _check_price_of),
    ("3. Budget pick", _check_cheapest_in),
    ("4. Health check", _check_status_family),
    ("5. Order by name", _check_place_order),
    ("6. Make it 3 cups", _check_change_quantity),
    ("7. Cancel button", _check_cancel_order),
    ("8. Stay logged in", _check_login_and_whoami),
    ("9. Day's income", _check_kitchen_income),
    ("10. Follow the signboards", _check_final_path),
]


def run_self_check():
    passed = 0
    for title, check in CHECKS:
        try:
            check()
        except NotImplementedError:
            print(f"[TODO]  {title}")
        except AssertionError as error:
            print(f"[FAIL]  {title} -> {error}")
        except Exception as error:
            print(f"[ERROR] {title} -> {type(error).__name__}: {error}")
        else:
            print(f"[PASS]  {title}")
            passed += 1
    print(f"\nScore: {passed}/{len(CHECKS)}")


if __name__ == "__main__":
    run_self_check()
