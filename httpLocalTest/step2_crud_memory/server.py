"""
STEP 2 - CRUD WITH A PYTHON DICT (no database yet)

Goal: Create, Read, Update, Delete products from Postman, with validation.
The products live in a Python dict, so they reset every time you restart.

Run (from the repo root):
    python httpLocalTest/step2_crud_memory/server.py

Postman (for POST and PUT: Body -> raw -> JSON):
    GET    http://127.0.0.1:8300/products      -> 200  all products
    GET    http://127.0.0.1:8300/products/1    -> 200  one product      (404 if not there)
    POST   http://127.0.0.1:8300/products      -> 201  the new product  (400 if the body is wrong)
           {"product_name": "Pencil", "category": "Stationery", "price": 5, "stock": 200}
    PUT    http://127.0.0.1:8300/products/1    -> 200  the updated product (all 4 fields needed)
           {"product_name": "Notebook", "category": "Stationery", "price": 50, "stock": 100}
    DELETE http://127.0.0.1:8300/products/2    -> 200  the deleted product

Stop: Ctrl+C in the terminal.
"""

import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "127.0.0.1"
PORT = 8300


# ------------------------------------------------------------------
# 1. The data (in memory). Same field names as the real MySQL table.
# ------------------------------------------------------------------
PRODUCTS = {
    1: {"product_id": 1, "product_name": "Notebook", "category": "Stationery", "price": 45, "stock": 120},
    2: {"product_id": 2, "product_name": "Ball Pen", "category": "Stationery", "price": 10, "stock": 500},
}
next_id = 3             # the id the next new product gets


# ------------------------------------------------------------------
# 2. Validation: is the JSON body a good product?
# ------------------------------------------------------------------
def validate(data):
    """Return an error message, or None if the data is fine."""
    if not isinstance(data, dict):
        return "Send a JSON object in the body"

    name = data.get("product_name")
    if not isinstance(name, str) or not name.strip():
        return "product_name is required and must be text"

    category = data.get("category")
    if not isinstance(category, str) or not category.strip():
        return "category is required and must be text"

    # In Python, True/False count as numbers, so they are refused first.
    price = data.get("price")
    if isinstance(price, bool) or not isinstance(price, (int, float)) or price < 0:
        return "price is required and must be a number, 0 or more"

    stock = data.get("stock")
    if isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
        return "stock is required and must be a whole number, 0 or more"

    return None


# ------------------------------------------------------------------
# 3. CRUD functions. Each returns the product, or None if not found.
#    In step 3 the same five names talk to MySQL instead.
# ------------------------------------------------------------------
def read_all():
    return list(PRODUCTS.values())


def read_one(product_id):
    return PRODUCTS.get(product_id)             # None if there is no such id


def create(data):
    global next_id
    product = {
        "product_id": next_id,
        "product_name": data["product_name"],
        "category": data["category"],
        "price": data["price"],
        "stock": data["stock"],
    }
    PRODUCTS[next_id] = product
    next_id += 1
    return product


def update(product_id, data):
    if product_id not in PRODUCTS:
        return None
    PRODUCTS[product_id] = {
        "product_id": product_id,
        "product_name": data["product_name"],
        "category": data["category"],
        "price": data["price"],
        "stock": data["stock"],
    }
    return PRODUCTS[product_id]


def delete(product_id):
    return PRODUCTS.pop(product_id, None)       # None if there is no such id


# ------------------------------------------------------------------
# 4. The server: reads the request, calls one CRUD function, answers.
# ------------------------------------------------------------------
def get_id(path):
    """'/products/3' -> 3.   Anything else -> None."""
    parts = path.strip("/").split("/")          # "/products/3" -> ["products", "3"]
    if len(parts) == 2 and parts[0] == "products" and parts[1].isdigit():
        return int(parts[1])
    return None


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):                           # READ
        if self.path == "/products":
            self.send_json(200, read_all())
            return
        product = read_one(get_id(self.path))
        if product is None:
            self.send_json(404, {"error": f"Not found: {self.path}"})
        else:
            self.send_json(200, product)

    def do_POST(self):                          # CREATE
        data = self.read_json()                 # read the body first, always
        if self.path != "/products":
            self.send_json(404, {"error": f"Not found: {self.path}"})
            return
        error = validate(data)
        if error:
            self.send_json(400, {"error": error})
            return
        self.send_json(201, create(data))       # 201 = Created

    def do_PUT(self):                           # UPDATE
        data = self.read_json()
        product_id = get_id(self.path)
        if read_one(product_id) is None:
            self.send_json(404, {"error": f"Not found: {self.path}"})
            return
        error = validate(data)
        if error:
            self.send_json(400, {"error": error})
            return
        self.send_json(200, update(product_id, data))

    def do_DELETE(self):                        # DELETE
        product = delete(get_id(self.path))
        if product is None:
            self.send_json(404, {"error": f"Not found: {self.path}"})
        else:
            self.send_json(200, {"deleted": product})

    # ---- two small helpers ----
    def read_json(self):
        """The JSON body as Python data, or None if it is empty or not valid JSON."""
        length = int(self.headers.get("Content-Length") or 0)
        try:
            return json.loads(self.rfile.read(length))
        except json.JSONDecodeError:
            return None

    def send_json(self, status, data):
        body = json.dumps(data, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


class Server(HTTPServer):
    allow_reuse_address = sys.platform != "win32"   # Windows: error if the port is busy


if __name__ == "__main__":
    server = Server((HOST, PORT), Handler)
    print(f"Server running on http://{HOST}:{PORT}   (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
