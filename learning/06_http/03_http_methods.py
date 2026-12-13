r"""
LESSON 3: HTTP METHODS - GET, POST, PUT, PATCH, DELETE
======================================================

REAL LIFE IDEA
--------------
At the chai shop counter you can say five kinds of things. The METHOD is
the verb of your request - it tells the server what kind of action you want.

    Method   At the chai shop                         Changes anything?
    ------   ----------------                         -----------------
    GET      "Show me the menu" / "Show my order"     No - just looking
    POST     "Here is a NEW order"                    Yes - creates something new
    PUT      "Throw away my order slip, use this      Yes - replaces it completely
              new full slip instead"
    PATCH    "Just change the quantity to 3"          Yes - changes a part
    DELETE   "Cancel my order"                        Yes - removes it

TWO WORDS INTERVIEWERS LOVE
---------------------------
SAFE       = does not change anything on the server.  Only GET (and HEAD).
IDEMPOTENT = doing it 5 times leaves the server the same as doing it once.

    Pressing the lift button 5 times -> still ONE lift comes.  (idempotent)
    Pressing "Pay Rs 500" 5 times    -> FIVE payments!         (NOT idempotent)
    That is why payment pages say "Do not press Back or Refresh".

    Method   Safe?   Idempotent?
    ------   -----   -----------
    GET      yes     yes
    POST     no      NO  - two POSTs = two orders
    PUT      no      yes - the same full slip twice = same order
    PATCH    no      not promised (depends on the change)
    DELETE   no      yes - after the first, it is already gone

SYNTAX (requests library)
-------------------------
    requests.get(url, params={...})       # read; options go in the query
    requests.post(url, json={...})        # create; data goes in the body
    requests.put(url, json={...})         # replace; send ALL fields
    requests.patch(url, json={...})       # update; send ONLY changed fields
    requests.delete(url)                  # remove

HOW TO RUN
----------
    python learning/06_http/03_http_methods.py
"""

import requests

from shop_server import start_in_background

BASE_URL = start_in_background()


def show(label, response):
    """Print one line per request: what we did and what came back."""
    print(f"{label:<34} -> {response.status_code}")


# ---------------------------------------------------------------
# Example 1: GET - look, don't touch
# ---------------------------------------------------------------
print("--- Example 1: GET ---")
response = requests.get(BASE_URL + "/menu/3")
show("GET /menu/3", response)                     # -> 200
print("   ", response.json())
# {'id': 3, 'name': 'Samosa', 'price': 15, 'category': 'snack'}


# ---------------------------------------------------------------
# Example 2: POST - create a new order
# ---------------------------------------------------------------
print("\n--- Example 2: POST ---")
new_order = {"customer": "Priya", "item_id": 1, "quantity": 2}   # 2 masala chai
response = requests.post(BASE_URL + "/orders", json=new_order)
show("POST /orders", response)                    # -> 201 (Created)

order = response.json()
order_id = order["id"]                            # the server chose the id
print("    New order id :", order_id)
print("    Total        : Rs", order["total"])    # 40
print("    Find it at   :", response.headers["Location"])   # /orders/1


# ---------------------------------------------------------------
# Example 3: GET it back
# ---------------------------------------------------------------
print("\n--- Example 3: GET the order ---")
response = requests.get(f"{BASE_URL}/orders/{order_id}")
show(f"GET /orders/{order_id}", response)         # -> 200
print("   ", response.json()["customer"], "ordered", response.json()["quantity"],
      response.json()["item_name"])               # Priya ordered 2 Masala Chai


# ---------------------------------------------------------------
# Example 4: PATCH changes a part, PUT replaces everything
# ---------------------------------------------------------------
print("\n--- Example 4: PATCH vs PUT ---")

# PATCH: "just make it 3" - customer and item stay the same
response = requests.patch(f"{BASE_URL}/orders/{order_id}", json={"quantity": 3})
show(f"PATCH /orders/{order_id} quantity=3", response)   # -> 200
print("    After PATCH:", response.json()["quantity"], response.json()["item_name"],
      "Rs", response.json()["total"])             # 3 Masala Chai Rs 60

# PUT: a whole new slip. Missing fields are NOT kept - so PUT needs all of them.
response = requests.put(f"{BASE_URL}/orders/{order_id}", json={"quantity": 4})
show(f"PUT /orders/{order_id} only quantity", response)  # -> 400
print("    Server says:", response.json()["error"])      # Missing field: customer

full_slip = {"customer": "Priya", "item_id": 3, "quantity": 4}   # 4 samosas
response = requests.put(f"{BASE_URL}/orders/{order_id}", json=full_slip)
show(f"PUT /orders/{order_id} full slip", response)      # -> 200
print("    After PUT:", response.json()["quantity"], response.json()["item_name"],
      "Rs", response.json()["total"])             # 4 Samosa Rs 60


# ---------------------------------------------------------------
# Example 5: DELETE - cancel it
# ---------------------------------------------------------------
print("\n--- Example 5: DELETE ---")
response = requests.delete(f"{BASE_URL}/orders/{order_id}")
show(f"DELETE /orders/{order_id}", response)      # -> 204 (No Content: done, nothing to say)

response = requests.get(f"{BASE_URL}/orders/{order_id}")
show(f"GET /orders/{order_id} after delete", response)   # -> 404 (it is gone)


# ---------------------------------------------------------------
# Example 6: Idempotent or not? See it happen
# ---------------------------------------------------------------
print("\n--- Example 6: POST twice vs PUT twice ---")
slip = {"customer": "Arun", "item_id": 2, "quantity": 1}

first = requests.post(BASE_URL + "/orders", json=slip).json()["id"]
second = requests.post(BASE_URL + "/orders", json=slip).json()["id"]
print("    POST twice -> two orders:", first, "and", second)   # two different ids

put_once = requests.put(f"{BASE_URL}/orders/{first}", json=slip).json()
put_twice = requests.put(f"{BASE_URL}/orders/{first}", json=slip).json()
print("    PUT twice  -> same result:", put_once == put_twice)  # True


# ---------------------------------------------------------------
# COMMON MISTAKES
# ---------------------------------------------------------------
print("\n--- Common mistakes ---")

# 1. Using a method the address does not support. The server answers
#    405 Method Not Allowed and lists the methods it does allow.
response = requests.delete(BASE_URL + "/menu")
show("DELETE /menu", response)                    # -> 405
print("    Allowed here:", response.headers["Allow"])   # GET

# 2. Using GET to change data, like  GET /orders/delete?id=5
#    Browsers, search engines and link previews call GET freely, so a GET
#    that deletes things will one day delete something by accident.
#
# 3. Sending only the changed field with PUT (Example 4). PUT replaces the
#    whole thing; use PATCH for small changes.


# ===============================================================
# PRACTICE ASSIGNMENTS  (write answers in learning/06_http/my_solutions/)
# ===============================================================
# 1. (Easy) Place an order for Meena: 2 Ginger Tea. Print the order id
#    and the total.
#
# 2. (Easy) Change Meena's order to 5 cups with PATCH, then GET it and
#    check the total is Rs 110.
#
# 3. (Medium) Use PUT to change Meena's order to 1 Bun Butter Jam. Then
#    DELETE it, and DELETE it again. What status codes did the two DELETEs
#    return? Is the SERVER STATE the same after each one? (That is what
#    idempotent means - the reply can differ, the state does not.)
#
# 4. (Medium) Write a function place_order(customer, item_name, quantity)
#    that finds the item id by NAME using GET /menu, then POSTs the order
#    and returns the order dict. place_order("Arun", "Samosa", 3)
#
# 5. (Hard) Write a function family_order(customer, wishes) where wishes
#    is a dict like {"Masala Chai": 3, "Samosa": 4}. Place one order per
#    item and return the grand total of all orders.
#
# 6. THINK AND WRITE (no code): which method fits each action on
#    Instagram, and is it safe / idempotent?
#    a) open your feed   b) upload a photo   c) change your bio
#    d) delete a comment  e) replace your profile picture  f) like a post
