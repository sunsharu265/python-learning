r"""
LESSON 4: STATUS CODES - THE SERVER'S ONE-NUMBER ANSWER
=======================================================

REAL LIFE IDEA
--------------
When you track a courier, you get short updates: "Delivered", "Address not
found", "Van broke down". Every HTTP response starts with a 3-digit STATUS
CODE that works the same way. The FIRST digit tells you the family:

    Family   Meaning                     Courier update
    ------   -------                     --------------
    1xx      Info - wait, still working  "Parcel received, processing"
    2xx      Success                     "Delivered"
    3xx      Go somewhere else           "Customer moved - forwarding to new address"
    4xx      CLIENT error - YOUR mistake "Wrong address" / "No such house"
    5xx      SERVER error - THEIR mistake "Our van broke down"

    Remember:  2 = good,  3 = go elsewhere,  4 = you messed up,  5 = they messed up.

THE CODES YOU WILL MEET EVERY DAY
---------------------------------
    200 OK                    Here is what you asked for
    201 Created               Your new thing was made (after POST)
    204 No Content            Done, nothing to send back (after DELETE)
    301 Moved Permanently     It lives at a new address now (see Location header)
    304 Not Modified          You already have the latest copy - use your cache
    400 Bad Request           Your request is wrong (missing field, bad value)
    401 Unauthorized          Who are you? Show your ID card first
    403 Forbidden             I know who you are, but you may not enter
    404 Not Found             Nothing at that address
    405 Method Not Allowed    That address doesn't support that method
    415 Unsupported Media     I can't read the body format you sent
    429 Too Many Requests     Slow down
    500 Internal Server Error The server crashed (a bug on THEIR side)
    503 Service Unavailable   Server overloaded or under maintenance

    401 vs 403 at an office gate:
        401 = you did not show any ID card.
        403 = you showed your visitor card, but it does not open the server room.

SYNTAX (requests)
-----------------
    response.status_code        # 404
    response.reason             # "Not Found"
    response.ok                 # True for codes below 400
    response.raise_for_status() # raises requests.HTTPError for 4xx and 5xx
    response.history            # the redirects that were followed (3xx)

HOW TO RUN
----------
    python learning/06_http/04_status_codes.py
"""

from http import HTTPStatus

import requests

from shop_server import start_in_background

BASE_URL = start_in_background()


# ---------------------------------------------------------------
# Example 1: Meet every family on our chai shop
# ---------------------------------------------------------------
print("--- Example 1: one request for each code ---")

order = {"customer": "Priya", "item_id": 1, "quantity": 2}
created = requests.post(BASE_URL + "/orders", json=order)
order_url = BASE_URL + created.headers["Location"]

tries = [
    ("GET    /menu", requests.get(BASE_URL + "/menu")),
    ("POST   /orders", created),
    ("DELETE the new order", requests.delete(order_url)),
    ("GET    /old-menu (no follow)", requests.get(BASE_URL + "/old-menu", allow_redirects=False)),
    ("POST   /orders missing quantity", requests.post(BASE_URL + "/orders", json={"customer": "Priya", "item_id": 1})),
    ("GET    /kitchen  no token", requests.get(BASE_URL + "/kitchen")),
    ("GET    /kitchen  wrong token", requests.get(BASE_URL + "/kitchen", headers={"Authorization": "Bearer guess"})),
    ("GET    /menu/99", requests.get(BASE_URL + "/menu/99")),
    ("DELETE /menu", requests.delete(BASE_URL + "/menu")),
    ("GET    /broken", requests.get(BASE_URL + "/broken")),
]
for label, response in tries:
    print(f"{label:<34} {response.status_code} {response.reason}")
# GET    /menu                       200 OK
# POST   /orders                     201 Created
# DELETE the new order               204 No Content
# GET    /old-menu (no follow)       301 Moved Permanently
# POST   /orders missing quantity    400 Bad Request
# GET    /kitchen  no token          401 Unauthorized
# GET    /kitchen  wrong token       403 Forbidden
# GET    /menu/99                    404 Not Found
# DELETE /menu                       405 Method Not Allowed
# GET    /broken                     500 Internal Server Error


# ---------------------------------------------------------------
# Example 2: Redirects (3xx) - requests follows them for you
# ---------------------------------------------------------------
print("\n--- Example 2: redirects ---")

response = requests.get(BASE_URL + "/old-menu")
print("Final status :", response.status_code)                     # 200
print("Final URL    :", response.url)                             # .../menu
print("On the way   :", [r.status_code for r in response.history])  # [301]

no_follow = requests.get(BASE_URL + "/old-menu", allow_redirects=False)
print("Moved to     :", no_follow.headers["Location"])            # /menu


# ---------------------------------------------------------------
# Example 3: Turn a number into words with http.HTTPStatus
# ---------------------------------------------------------------
print("\n--- Example 3: explain any code ---")

FAMILIES = {1: "info", 2: "success", 3: "go elsewhere",
            4: "client error - fix your request", 5: "server error - not your fault"}


def explain(code):
    phrase = HTTPStatus(code).phrase           # 404 -> "Not Found"
    family = FAMILIES[code // 100]             # 404 // 100 -> 4
    return f"{code} {phrase} ({family})"


for code in (200, 201, 301, 401, 403, 429, 503):
    print(explain(code))
# 200 OK (success)
# 201 Created (success)
# 301 Moved Permanently (go elsewhere)
# 401 Unauthorized (client error - fix your request)
# ...


# ---------------------------------------------------------------
# Example 4: React to the code like a real program
# ---------------------------------------------------------------
print("\n--- Example 4: handle each family ---")


def get_menu_item(item_id):
    response = requests.get(f"{BASE_URL}/menu/{item_id}")
    if response.status_code == 200:
        return response.json()["name"]
    if response.status_code == 404:
        return f"Item {item_id} is not on the menu"
    if response.status_code >= 500:
        return "The shop has a problem - try again later"
    return f"Unexpected answer: {response.status_code}"


print(get_menu_item(2))      # Filter Coffee
print(get_menu_item(42))     # Item 42 is not on the menu

# raise_for_status(): turn 4xx/5xx into an exception you can catch
try:
    requests.get(BASE_URL + "/broken").raise_for_status()
except requests.HTTPError as error:
    print("Caught:", error.response.status_code, error.response.json()["error"])
    # Caught: 500 Internal Server Error - the kitchen had a problem


# ---------------------------------------------------------------
# COMMON MISTAKES
# ---------------------------------------------------------------
# 1. Not checking the status at all. response.json() on a 404 page gives
#    you the ERROR message, not the data - and your program carries on
#    with wrong data. Always check status_code (or raise_for_status()).
#
# 2. Thinking requests raises an error for 404 or 500. It does not! Only
#    network failures raise. A 500 is still a normal "response".
#
# 3. Mixing up 401 and 403. 401: not logged in / no token. 403: logged in,
#    but not allowed. Logging in again fixes 401, never 403.


# ===============================================================
# PRACTICE ASSIGNMENTS  (write answers in learning/06_http/my_solutions/)
# ===============================================================
# 1. (Easy) Make the chai shop return 415. (Hint: lesson 3 sent JSON with
#    json=. What if you send the order with data= instead?) Print the code
#    and the error message.
#
# 2. (Easy) For each code in [100, 202, 302, 304, 409, 418, 502], print
#    explain(code). Look up any you have never seen.
#
# 3. (Medium) Write safe_get(path) that returns the JSON for 2xx, returns
#    None for 404, and raises an exception with a clear message for
#    anything else. Try it on /menu/1, /menu/99 and /broken.
#
# 4. (Medium) Write a function that takes a list of paths and returns a
#    dict counting how many answers fell in each family, like
#    {"2xx": 3, "4xx": 2, "5xx": 1}.
#
# 5. (Hard) Real apps RETRY on 5xx but never on 4xx (a 4xx will fail the
#    same way again). Write get_with_retry(path, tries=3) that retries
#    only on 5xx, waiting 1 second between tries (time.sleep), and prints
#    each attempt. Test it with /broken and /menu/99.
#
# 6. THINK AND WRITE (no code): which status code should each answer be?
#    a) You book a train ticket successfully   b) The PNR number does not exist
#    c) You are not logged in to IRCTC         d) IRCTC is down at 10 AM Tatkal time
#    e) You try to cancel someone else's ticket
