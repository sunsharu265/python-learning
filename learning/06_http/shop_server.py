"""
CHAI SHOP SERVER - a tiny pretend website that runs on YOUR computer
====================================================================

Every HTTP lesson talks to this server, so you can practise without the
internet and always get the same answers.

Two ways to use it
------------------
1. Lessons start it for you, in the background:

       from shop_server import start_in_background
       BASE_URL = start_in_background()        # "http://127.0.0.1:8765"

2. Run it on its own and visit it in your browser:

       python learning/06_http/shop_server.py
       then open  http://127.0.0.1:8765/  in Chrome / Edge
       press Ctrl+C in the terminal to close the shop

You do NOT need to understand this file yet. Read it again after lesson 05 -
you will recognise almost everything. In topic 7 (REST API) you will build
servers like this yourself.

WHAT THE SHOP UNDERSTANDS (its "endpoints")
-------------------------------------------
GET    /                 welcome page (HTML)
GET    /style.css        the welcome page's stylesheet
GET    /menu             all menu items (JSON). Filters: ?category=tea&max_price=20
GET    /menu/<id>        one menu item
GET    /old-menu         the menu moved -> redirects you to /menu (301)
POST   /orders           place an order. JSON body:
                             {"customer": "Priya", "item_id": 1, "quantity": 2}
GET    /orders/<id>      see one order
PUT    /orders/<id>      replace a whole order (send all three fields)
PATCH  /orders/<id>      change some fields, for example {"quantity": 3}
DELETE /orders/<id>      cancel an order
GET    /kitchen          every order - staff only. Needs the header
                             Authorization: Bearer chai-staff-123
POST   /login            JSON body {"name": "Priya"} -> gives you a session cookie
GET    /me               "who am I?" - needs the session cookie
POST   /logout           forget the session
ANY    /echo             sends back exactly what it received
GET    /broken           a page with a bug in it, to show a 500 error
"""

import json
import secrets
import sys
import threading
import urllib.error
import urllib.request
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

HOST = "127.0.0.1"          # "this computer" - nobody else can reach it
PORT = 8765                 # the door number the shop listens on
BASE_URL = f"http://{HOST}:{PORT}"
STAFF_TOKEN = "chai-staff-123"

MENU = {
    1: {"id": 1, "name": "Masala Chai", "price": 20, "category": "tea"},
    2: {"id": 2, "name": "Filter Coffee", "price": 25, "category": "coffee"},
    3: {"id": 3, "name": "Samosa", "price": 15, "category": "snack"},
    4: {"id": 4, "name": "Bun Butter Jam", "price": 30, "category": "snack"},
    5: {"id": 5, "name": "Ginger Tea", "price": 22, "category": "tea"},
}

ORDERS = {}                 # order id -> order dict
SESSIONS = {}               # session token -> customer name
_state_lock = threading.Lock()
_next_order_id = 1
_quiet = False              # True = do not print a log line for every request

HOME_PAGE = """<!DOCTYPE html>
<html>
<head>
  <title>Chai Shop</title>
  <link rel="stylesheet" href="/style.css">
</head>
<body>
  <h1>Welcome to the Chai Shop</h1>
  <p>This page is served by learning/06_http/shop_server.py</p>
  <ul>
    <li><a href="/menu">See the menu (JSON)</a></li>
    <li><a href="/menu?category=tea">Only tea</a></li>
    <li><a href="/old-menu">Old menu link (redirects)</a></li>
    <li><a href="/echo">Echo - see what your browser sent</a></li>
  </ul>
</body>
</html>
"""

STYLE_CSS = "body { font-family: Arial, sans-serif; background: #fdf6ec; }\n"

# (path pattern, {method: handler method name}). "<id>" matches a number.
ROUTES = [
    ("/", {"GET": "home"}),
    ("/style.css", {"GET": "style"}),
    ("/menu", {"GET": "list_menu",}),
    ("/menu/<id>", {"GET": "get_menu_item"}),
    ("/old-menu", {"GET": "old_menu"}),
    ("/orders", {"POST": "create_order"}),
    ("/orders/<id>", {"GET": "get_order", "PUT": "replace_order",
                      "PATCH": "update_order", "DELETE": "delete_order"}),
    ("/kitchen", {"GET": "kitchen"}),
    ("/login", {"POST": "login"}),
    ("/me", {"GET": "me"}),
    ("/logout", {"POST": "logout"}),
    ("/echo", {m: "echo" for m in ("GET", "POST", "PUT", "PATCH", "DELETE")}),
    ("/broken", {"GET": "broken"}),
]


class BadRequest(Exception):
    """Raised when the client sent something the shop cannot accept."""

    def __init__(self, status, message):
        super().__init__(message)
        self.status = status
        self.message = message


def _match(pattern, path):
    """Return (True, id_or_None) if the path fits the pattern."""
    pattern_parts = [p for p in pattern.split("/") if p]
    path_parts = [p for p in path.split("/") if p]
    if len(pattern_parts) != len(path_parts):
        return False, None
    found_id = None
    for want, got in zip(pattern_parts, path_parts):
        if want == "<id>":
            if not got.isdigit():
                return False, None
            found_id = int(got)
        elif want != got:
            return False, None
    return True, found_id


class ShopHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server_version = "ChaiShop/1.0"

    def version_string(self):
        return self.server_version          # the "Server:" header

    # ----------------------------------------------------------- routing
    def do_GET(self):
        self._dispatch("GET")

    def do_POST(self):
        self._dispatch("POST")

    def do_PUT(self):
        self._dispatch("PUT")

    def do_PATCH(self):
        self._dispatch("PATCH")

    def do_DELETE(self):
        self._dispatch("DELETE")

    def _dispatch(self, method):
        url = urlparse(self.path)
        self.query = parse_qs(url.query)
        self.raw_body = self._read_raw_body()
        for pattern, methods in ROUTES:
            matched, item_id = _match(pattern, url.path)
            if not matched:
                continue
            if method not in methods:
                allowed = ", ".join(methods)
                self._send_json(405, {"error": f"{method} is not allowed on {url.path}",
                                      "allowed": allowed}, {"Allow": allowed})
                return
            handler = getattr(self, methods[method])
            try:
                if item_id is None:
                    handler()
                else:
                    handler(item_id)
            except BadRequest as problem:
                self._send_json(problem.status, {"error": problem.message})
            except Exception:
                self._send_json(500, {"error": "Internal Server Error - the kitchen had a problem"})
            return
        self._send_json(404, {"error": f"Nothing at {url.path}"})

    # ----------------------------------------------------------- helpers
    def _read_raw_body(self):
        length = int(self.headers.get("Content-Length") or 0)
        return self.rfile.read(length) if length else b""

    def _send(self, status, body=b"", content_type=None, extra_headers=None):
        self.send_response(status)
        if content_type:
            self.send_header("Content-Type", content_type)
        if status != 204:
            self.send_header("Content-Length", str(len(body)))
        for name, value in (extra_headers or {}).items():
            self.send_header(name, value)
        self.end_headers()
        if body and status != 204:
            self.wfile.write(body)

    def _send_json(self, status, data, extra_headers=None):
        body = json.dumps(data, indent=2).encode("utf-8")
        self._send(status, body, "application/json", extra_headers)

    def _json_body(self):
        content_type = self.headers.get("Content-Type", "")
        if not content_type.startswith("application/json"):
            raise BadRequest(415, "Send the body as JSON (Content-Type: application/json)")
        try:
            data = json.loads(self.raw_body or b"null")
        except json.JSONDecodeError:
            raise BadRequest(400, "The body is not valid JSON")
        if not isinstance(data, dict):
            raise BadRequest(400, "The body must be a JSON object, like {\"quantity\": 2}")
        return data

    def _session_name(self):
        cookie = SimpleCookie(self.headers.get("Cookie", ""))
        token = cookie["session"].value if "session" in cookie else None
        return token, SESSIONS.get(token)

    def log_message(self, format, *args):
        if not _quiet:
            sys.stderr.write(f"[shop] {self.command} {self.path} -> {args[1] if len(args) > 1 else ''}\n")

    # ----------------------------------------------------------- pages
    def home(self):
        self._send(200, HOME_PAGE.encode("utf-8"), "text/html; charset=utf-8")

    def style(self):
        self._send(200, STYLE_CSS.encode("utf-8"), "text/css")

    def list_menu(self):
        items = list(MENU.values())
        if "category" in self.query:
            items = [i for i in items if i["category"] == self.query["category"][0]]
        if "max_price" in self.query:
            limit = self.query["max_price"][0]
            if not limit.isdigit():
                raise BadRequest(400, "max_price must be a whole number")
            items = [i for i in items if i["price"] <= int(limit)]
        self._send_json(200, items)

    def get_menu_item(self, item_id):
        if item_id not in MENU:
            raise BadRequest(404, f"No menu item with id {item_id}")
        self._send_json(200, MENU[item_id])
    def old_menu(self):
        self._send(301, extra_headers={"Location": "/menu"})

    # ----------------------------------------------------------- orders
    def _clean_order_fields(self, data, need_all):
        fields = {}
        for name in ("customer", "item_id", "quantity"):
            if name not in data:
                if need_all:
                    raise BadRequest(400, f"Missing field: {name}")
                continue
            fields[name] = data[name]
        if not fields:
            raise BadRequest(400, "Send at least one of: customer, item_id, quantity")
        if "customer" in fields and (not isinstance(fields["customer"], str) or not fields["customer"].strip()):
            raise BadRequest(400, "customer must be a non-empty name")
        if "item_id" in fields and fields["item_id"] not in MENU:
            raise BadRequest(400, f"No menu item with id {fields['item_id']!r}")
        if "quantity" in fields:
            quantity = fields["quantity"]
            if not isinstance(quantity, int) or isinstance(quantity, bool) or not 1 <= quantity <= 20:
                raise BadRequest(400, "quantity must be a whole number from 1 to 20")
        return fields

    @staticmethod
    def _priced(order):
        item = MENU[order["item_id"]]
        order["item_name"] = item["name"]
        order["total"] = item["price"] * order["quantity"]
        return order

    def _find_order(self, order_id):
        if order_id not in ORDERS:
            raise BadRequest(404, f"No order with id {order_id}")
        return ORDERS[order_id]

    def create_order(self):
        global _next_order_id
        fields = self._clean_order_fields(self._json_body(), need_all=True)
        with _state_lock:
            order_id = _next_order_id
            _next_order_id += 1
            order = self._priced({"id": order_id, **fields, "status": "placed"})
            ORDERS[order_id] = order
        self._send_json(201, order, {"Location": f"/orders/{order_id}"})

    def get_order(self, order_id):
        self._send_json(200, self._find_order(order_id))

    def replace_order(self, order_id):
        self._find_order(order_id)
        fields = self._clean_order_fields(self._json_body(), need_all=True)
        with _state_lock:
            ORDERS[order_id] = self._priced({"id": order_id, **fields, "status": "placed"})
        self._send_json(200, ORDERS[order_id])

    def update_order(self, order_id):
        order = self._find_order(order_id)
        fields = self._clean_order_fields(self._json_body(), need_all=False)
        with _state_lock:
            order.update(fields)
            self._priced(order)
        self._send_json(200, order)

    def delete_order(self, order_id):
        self._find_order(order_id)
        with _state_lock:
            del ORDERS[order_id]
        self._send(204)

    def kitchen(self):
        auth = self.headers.get("Authorization")
        if not auth:
            self._send_json(401, {"error": "Staff only. Who are you? Send an Authorization header."},
                            {"WWW-Authenticate": "Bearer"})
            return
        if auth != f"Bearer {STAFF_TOKEN}":
            self._send_json(403, {"error": "That token is not allowed in the kitchen."})
            return
        self._send_json(200, list(ORDERS.values()))

    # ----------------------------------------------------------- sessions
    def login(self):
        data = self._json_body()
        name = data.get("name")
        if not isinstance(name, str) or not name.strip():
            raise BadRequest(400, "Send your name, like {\"name\": \"Priya\"}")
        token = secrets.token_hex(8)
        SESSIONS[token] = name.strip()
        self._send_json(200, {"message": f"Welcome, {name.strip()}!"},
                        {"Set-Cookie": f"session={token}; Path=/; HttpOnly; SameSite=Lax"})

    def me(self):
        _, name = self._session_name()
        if name is None:
            raise BadRequest(401, "I don't know you. Log in first (POST /login).")
        self._send_json(200, {"name": name})

    def logout(self):
        token, name = self._session_name()
        SESSIONS.pop(token, None)
        self._send_json(200, {"message": f"Bye, {name or 'stranger'}!"},
                        {"Set-Cookie": "session=; Path=/; Max-Age=0"})

    # ----------------------------------------------------------- tools
    def echo(self):
        self._send_json(200, {
            "method": self.command,
            "path": self.path,
            "headers": dict(self.headers),
            "body": self.raw_body.decode("utf-8", errors="replace"),
        })

    def broken(self):
        prices = [20, 25, 15]
        return prices[10]          # a bug on purpose: there is no item 10


class ChaiShopServer(ThreadingHTTPServer):
    # On Windows, "reuse address" lets two programs share one port, which
    # would mix up their requests, so only turn it on elsewhere.
    allow_reuse_address = sys.platform != "win32"
    daemon_threads = True


def _shop_already_open():
    try:
        with urllib.request.urlopen(BASE_URL + "/menu", timeout=1) as response:
            return response.headers.get("Server", "").startswith("ChaiShop")
    except (urllib.error.URLError, OSError):
        return False


def start_in_background(quiet=True):
    """Open the shop in a background thread and return its base URL.

    If the shop is already open (for example you ran shop_server.py in
    another terminal), that one is used instead.
    """
    global _quiet
    try:
        server = ChaiShopServer((HOST, PORT), ShopHandler)
    except OSError:
        if _shop_already_open():
            return BASE_URL
        raise RuntimeError(
            f"Port {PORT} is used by another program. Close it, or change PORT in shop_server.py"
        )
    _quiet = quiet
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return BASE_URL


if __name__ == "__main__":
    shop = ChaiShopServer((HOST, PORT), ShopHandler)
    print(f"The chai shop is open at {BASE_URL}/   (press Ctrl+C to close)")
    try:
        shop.serve_forever()
    except KeyboardInterrupt:
        print("\nShop closed.")
