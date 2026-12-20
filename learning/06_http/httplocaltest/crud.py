"""
SAMPLE 2: A SIMPLE CRUD API
===========================

REAL LIFE IDEA
--------------
Think of the menu board at a chai shop. Only four things ever happen to it:

    At the chai shop                         CRUD        HTTP method   Path
    ----------------                         ----        -----------   ----
    Owner writes a new item: "Vada Rs 12"    Create      POST          /items
    Customers read the whole board           Read        GET           /items
    A customer reads one line of the board   Read        GET           /items/2
    Owner changes Samosa from Rs 15 to 18    Update      PUT           /items/2
    Owner wipes off Filter Coffee (sold out) Delete      DELETE        /items/3

CRUD = Create, Read, Update, Delete. Almost every app is CRUD underneath:
Swiggy orders, IRCTC bookings, Instagram posts, a school register.

This file does it in two layers, like a shop with a kitchen and a counter:

    KITCHEN  = 4 plain Python functions that change the MENU dict.
               They know nothing about HTTP.          (Example 1)
    COUNTER  = the handler. It reads the request, calls the right kitchen
               function, and sends back JSON.         (Examples 2 and 3)

Every item has an "id": a number that never changes, like a roll number
in a school register. The id in the path (/items/2) says which item.

SYNTAX
------
    POST   /items        body {"name": "Vada", "price": 12}   -> 201 Created + new item
    GET    /items                                             -> 200 OK + list of items
    GET    /items/<id>                                        -> 200 OK + one item, or 404
    PUT    /items/<id>   body {"name": "Samosa", "price": 18} -> 200 OK + updated item, or 404
    DELETE /items/<id>                                        -> 200 OK + deleted item, or 404

    Wrong or missing body on POST / PUT                       -> 400 Bad Request

HOW TO RUN
----------
1. Start the API from the repo root:

       python learning/06_http/httplocaltest/crud.py

   You should see:

       Chai shop CRUD API is open at http://127.0.0.1:8200
       Press Ctrl+C to close it.

2. In the Postman desktop app, send these requests IN THIS ORDER.
   For POST and PUT: Body tab -> raw -> JSON, then type the body.

   Step 1. READ all       GET     http://127.0.0.1:8200/items
       200 OK
           [
             {"id": 1, "name": "Masala Chai", "price": 20},
             {"id": 2, "name": "Samosa", "price": 15},
             {"id": 3, "name": "Filter Coffee", "price": 25}
           ]
       (Postman shows each field on its own line; same data.)

   Step 2. READ one       GET     http://127.0.0.1:8200/items/2
       200 OK
           {"id": 2, "name": "Samosa", "price": 15}

   Step 3. CREATE         POST    http://127.0.0.1:8200/items
       Body: {"name": "Vada", "price": 12}
       201 Created
           {"id": 4, "name": "Vada", "price": 12}

   Step 4. UPDATE         PUT     http://127.0.0.1:8200/items/2
       Body: {"name": "Samosa", "price": 18}
       200 OK
           {"id": 2, "name": "Samosa", "price": 18}

   Step 5. DELETE         DELETE  http://127.0.0.1:8200/items/3
       200 OK
           {"message": "Deleted Filter Coffee", "item": {"id": 3, "name": "Filter Coffee", "price": 25}}

   Step 6. READ all again GET     http://127.0.0.1:8200/items
       200 OK
           [
             {"id": 1, "name": "Masala Chai", "price": 20},
             {"id": 2, "name": "Samosa", "price": 18},
             {"id": 4, "name": "Vada", "price": 12}
           ]
       Samosa costs 18 now, Filter Coffee is gone, Vada is new.

   Step 7. Something that is not there   GET  http://127.0.0.1:8200/items/99
       404 Not Found
           {"error": "No item with id 99"}

   Step 8. A bad body     POST    http://127.0.0.1:8200/items
       Body: {"name": "Idli"}            (price is missing)
       400 Bad Request
           {"error": "Send JSON like {\"name\": \"Vada\", \"price\": 12}"}

3. Press Ctrl+C to close it. Start it again and send Step 1: the menu is
   back to the first 3 items. The data lives only in memory (a Python dict),
   so it is lost when the program stops. A real API keeps it in a database,
   such as MySQL.
"""

import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "127.0.0.1"      # "this computer" only
PORT = 8200             # a different counter from server.py (8100), so both can run

# The menu board: id -> item. A dict lets us find an item by its id quickly.
MENU = {
    1: {"id": 1, "name": "Masala Chai", "price": 20},
    2: {"id": 2, "name": "Samosa", "price": 15},
    3: {"id": 3, "name": "Filter Coffee", "price": 25},
}
next_id = 4             # the id the next new item will get


# ---------------------------------------------------------------
# Example 1: the KITCHEN - CRUD as plain Python functions
# ---------------------------------------------------------------
# No HTTP here. Each function returns the item it worked on, or None when
# there is no item with that id. The counter (Example 3) uses that None to
# decide on a 404.

def create_item(name, price):
    """C - add a new item and give it the next id."""
    global next_id                      # we change the module-level variable
    item = {"id": next_id, "name": name, "price": price}
    MENU[next_id] = item
    next_id += 1                        # an id is never reused, even after a delete
    return item


def read_all_items():
    """R - every item, as a list."""
    return list(MENU.values())


def read_item(item_id):
    """R - one item, or None if that id does not exist."""
    return MENU.get(item_id)            # .get() gives None instead of a KeyError


def update_item(item_id, name, price):
    """U - replace an item's name and price. None if the id does not exist."""
    if item_id not in MENU:
        return None
    MENU[item_id] = {"id": item_id, "name": name, "price": price}
    return MENU[item_id]


def delete_item(item_id):
    """D - remove an item and return it. None if the id does not exist."""
    return MENU.pop(item_id, None)      # .pop(key, None) gives None instead of a KeyError


# ---------------------------------------------------------------
# Example 2: the COUNTER's helpers
# ---------------------------------------------------------------
class CrudHandler(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        """Send Python data back as a JSON answer with a status code."""
        body = json.dumps(data, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json_body(self):
        """Read the JSON body. Return a dict, or None if it is empty or broken."""
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length)
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            return None
        if not isinstance(data, dict):
            return None
        return data

    def item_id_from_path(self):
        """'/items/3' -> 3.   Anything else ('/items', '/items/abc') -> None."""
        parts = self.path.strip("/").split("/")     # "/items/3" -> ["items", "3"]
        if len(parts) == 2 and parts[0] == "items" and parts[1].isdigit():
            return int(parts[1])
        return None

    def send_bad_body(self):
        self.send_json(400, {"error": 'Send JSON like {"name": "Vada", "price": 12}'})

    def send_not_found(self, item_id):
        if item_id is None:                          # the path itself is wrong
            self.send_json(404, {"error": f"Nothing at {self.path}"})
        else:                                        # the path is fine, the item is not there
            self.send_json(404, {"error": f"No item with id {item_id}"})

    # ---------------------------------------------------------------
    # Example 3: the COUNTER - one method per HTTP method
    # ---------------------------------------------------------------
    # Each do_XXX method does three small things:
    #   1. read what the customer asked for (path, body)
    #   2. call ONE kitchen function
    #   3. send back the result with the right status code

    def do_GET(self):                                # READ
        if self.path == "/items":                    # GET /items -> the whole board
            self.send_json(200, read_all_items())
            return
        item_id = self.item_id_from_path()           # GET /items/2 -> one line
        item = read_item(item_id)
        if item is None:
            self.send_not_found(item_id)
        else:
            self.send_json(200, item)

    def do_POST(self):                               # CREATE
        data = self.read_json_body()                 # read the body first, always
        if self.path != "/items":
            self.send_not_found(None)
        elif data is None or "name" not in data or "price" not in data:
            self.send_bad_body()
        else:
            item = create_item(data["name"], data["price"])
            self.send_json(201, item)                # 201 = "Created"

    def do_PUT(self):                                # UPDATE
        data = self.read_json_body()
        item_id = self.item_id_from_path()
        if data is None or "name" not in data or "price" not in data:
            self.send_bad_body()
            return
        item = update_item(item_id, data["name"], data["price"])
        if item is None:
            self.send_not_found(item_id)
        else:
            self.send_json(200, item)

    def do_DELETE(self):                             # DELETE
        item_id = self.item_id_from_path()
        item = delete_item(item_id)
        if item is None:
            self.send_not_found(item_id)
        else:
            self.send_json(200, {"message": f"Deleted {item['name']}", "item": item})


# ---------------------------------------------------------------
# Example 4: open the shop
# ---------------------------------------------------------------
class ShopServer(HTTPServer):
    # Windows: refuse a busy port instead of silently sharing it (see server.py).
    allow_reuse_address = sys.platform != "win32"


if __name__ == "__main__":
    try:
        server = ShopServer((HOST, PORT), CrudHandler)
    except OSError:
        print(f"Port {PORT} is busy. Is this API already running in another terminal?")
        sys.exit(1)

    print(f"Chai shop CRUD API is open at http://{HOST}:{PORT}")
    print("Press Ctrl+C to close it.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()
        print("\nShop closed.")


# ---------------------------------------------------------------
# COMMON MISTAKES
# ---------------------------------------------------------------
# 1. Choosing "Text" instead of "JSON" in Postman's Body -> raw dropdown, or
#    leaving the body on "none". With "none" nothing is sent, so you get
#    400 Bad Request. Fix: Body -> raw -> JSON, and type the JSON.
#
# 2. Sending PUT or DELETE to /items without an id. The server cannot know
#    WHICH item you mean, so you get 404 "Nothing at /items".
#    Fix: put the id in the path: /items/2
#
# 3. Expecting the data to survive a restart. MENU is a normal Python dict
#    in memory. Ctrl+C throws it away, and the next start begins again with
#    the 3 starting items. That is normal for this sample.
#
# 4. Sending the price as text: {"name": "Vada", "price": "12"}. It is
#    accepted (this sample does not check types yet), and "12" is stored as
#    a string, not a number. Practice problem 4 fixes this.


# ===============================================================
# PRACTICE ASSIGNMENTS
# (copy this file to learning/06_http/my_solutions/ and change the copy)
# ===============================================================
# 1. (Easy) In Postman, add three snacks of your choice (POST), read them
#    back one by one (GET /items/<id>), then delete one. Write down every
#    status code you saw, and what each one means.
#
# 2. (Easy) DELETE the same item twice. What do you get the second time,
#    and why is that the right answer?
#
# 3. (Medium) Add GET /items/count that answers {"count": 3} (the number
#    of items on the board). Careful: item_id_from_path() must not get
#    confused by "count". Test what /items/count returned BEFORE your change.
#
# 4. (Medium) Validation: reject a POST or PUT when "price" is not a whole
#    number, or is 0 or less, or when "name" is empty. Answer 400 with a
#    message that says exactly what is wrong, for example
#    {"error": "price must be a whole number above 0"}.
#    Hint: isinstance(True, int) is True in Python. Should true be a price?
#
# 5. (Hard) Add PATCH /items/<id> that changes ONLY the fields that were
#    sent. {"price": 22} changes the price and keeps the name.
#    Write update_item_partly() in the KITCHEN first, then call it from
#    a new do_PATCH at the COUNTER. Compare it with PUT in Postman.
#
# 6. THINK AND WRITE (no code): Meena's school register has students with
#    roll numbers. Write the 5 requests (method + path + body) a CRUD API
#    for the register would need: add a student, see all, see one, change a
#    phone number, remove a student who left. Why should the roll number
#    never be reused?
